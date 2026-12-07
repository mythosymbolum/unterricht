// Minimal QR encoder (byte mode, ECC L), after Nayuki's reference algorithm. Returns boolean[][] (true = dark).
var QR = (function () {
  var ECC = [-1, 7, 10, 15, 20, 26, 18, 20, 24, 30, 18, 20, 24, 26, 30, 22, 24, 28, 30, 28, 28, 28, 28, 30, 30, 26, 28, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30];
  var BLK = [-1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 4, 4, 4, 4, 4, 6, 6, 6, 6, 7, 8, 8, 9, 9, 10, 12, 12, 12, 13, 14, 15, 16, 17, 18, 19, 19, 20, 21, 22, 24, 25];
  function rawMods(v) { var r = (16 * v + 128) * v + 64; if (v >= 2) { var n = Math.floor(v / 7) + 2; r -= (25 * n - 10) * n - 55; if (v >= 7) r -= 36; } return r; }
  function dataCw(v) { return Math.floor(rawMods(v) / 8) - ECC[v] * BLK[v]; }
  function mul(x, y) { var z = 0; for (var i = 7; i >= 0; i--) { z = (z << 1) ^ ((z >>> 7) * 0x11D); z ^= ((y >>> i) & 1) * x; } return z & 255; }
  function rsDiv(d) { var r = []; for (var i = 0; i < d; i++) r.push(0); r[d - 1] = 1; var root = 1; for (i = 0; i < d; i++) { for (var j = 0; j < d; j++) { r[j] = mul(r[j], root); if (j + 1 < d) r[j] ^= r[j + 1]; } root = mul(root, 2); } return r; }
  function rsRem(data, div) { var r = div.map(function () { return 0; }); data.forEach(function (b) { var f = b ^ r.shift(); r.push(0); div.forEach(function (c, i) { r[i] ^= mul(c, f); }); }); return r; }
  function alignPos(v) { if (v == 1) return []; var n = Math.floor(v / 7) + 2; var step = Math.floor((v * 8 + n * 3 + 5) / (n * 4 - 4)) * 2; var res = [6]; for (var p = v * 4 + 10; res.length < n; p -= step) res.splice(1, 0, p); return res; }
  function encode(bytes, forceMask) {
    var v, cap;
    for (v = 1; v <= 40; v++) { cap = dataCw(v) * 8; var need = 4 + (v < 10 ? 8 : 16) + bytes.length * 8; if (need <= cap) break; }
    if (v > 40) throw new Error('Daten zu lang für QR');
    var bits = [];
    function put(val, len) { for (var i = len - 1; i >= 0; i--) bits.push((val >>> i) & 1); }
    put(4, 4); put(bytes.length, v < 10 ? 8 : 16); bytes.forEach(function (b) { put(b, 8); });
    put(0, Math.min(4, cap - bits.length)); put(0, (8 - bits.length % 8) % 8);
    for (var pad = 0xEC; bits.length < cap; pad ^= 0xEC ^ 0x11) put(pad, 8);
    var data = []; for (var i = 0; i < bits.length; i += 8) { var b = 0; for (var k = 0; k < 8; k++) b = (b << 1) | bits[i + k]; data.push(b); }
    // ECC + interleave
    var nb = BLK[v], el = ECC[v], raw = Math.floor(rawMods(v) / 8), nShort = nb - raw % nb, sLen = Math.floor(raw / nb);
    var blocks = [], div = rsDiv(el), p = 0;
    for (i = 0; i < nb; i++) { var dat = data.slice(p, p + sLen - el + (i < nShort ? 0 : 1)); p += dat.length; var ec = rsRem(dat, div); if (i < nShort) dat.push(0); blocks.push(dat.concat(ec)); }
    var cw = [];
    for (i = 0; i < blocks[0].length; i++) for (var j = 0; j < nb; j++) if (i != sLen - el || j >= nShort) cw.push(blocks[j][i]);
    // matrix
    var size = v * 4 + 17, M = [], F = [];
    for (i = 0; i < size; i++) { M.push(new Array(size).fill(false)); F.push(new Array(size).fill(false)); }
    function sf(x, y, d) { M[y][x] = d; F[y][x] = true; }
    for (i = 0; i < size; i++) { sf(6, i, i % 2 == 0); sf(i, 6, i % 2 == 0); }
    [[3, 3], [size - 4, 3], [3, size - 4]].forEach(function (c) {
      for (var dy = -4; dy <= 4; dy++) for (var dx = -4; dx <= 4; dx++) { var x = c[0] + dx, y = c[1] + dy; if (x >= 0 && x < size && y >= 0 && y < size) { var dist = Math.max(Math.abs(dx), Math.abs(dy)); sf(x, y, dist != 2 && dist != 4); } }
    });
    var ap = alignPos(v), na = ap.length;
    for (i = 0; i < na; i++) for (j = 0; j < na; j++) {
      if ((i == 0 && j == 0) || (i == 0 && j == na - 1) || (i == na - 1 && j == 0)) continue;
      for (var dy = -2; dy <= 2; dy++) for (var dx = -2; dx <= 2; dx++) sf(ap[i] + dx, ap[j] + dy, Math.max(Math.abs(dx), Math.abs(dy)) != 1);
    }
    function drawFormat(mask) {
      var d = (1 << 3) | mask, r = d; for (var i = 0; i < 10; i++) r = (r << 1) ^ ((r >>> 9) * 0x537);
      var b = ((d << 10) | r) ^ 0x5412; function g(i) { return ((b >>> i) & 1) != 0; }
      for (i = 0; i <= 5; i++) sf(8, i, g(i)); sf(8, 7, g(6)); sf(8, 8, g(7)); sf(7, 8, g(8));
      for (i = 9; i < 15; i++) sf(14 - i, 8, g(i));
      for (i = 0; i < 8; i++) sf(size - 1 - i, 8, g(i));
      for (i = 8; i < 15; i++) sf(8, size - 15 + i, g(i));
      sf(8, size - 8, true);
    }
    drawFormat(0);
    if (v >= 7) { var r = v; for (i = 0; i < 12; i++) r = (r << 1) ^ ((r >>> 11) * 0x1F25); var vb = (v << 12) | r;
      for (i = 0; i < 18; i++) { var bit = ((vb >>> i) & 1) != 0, a = size - 11 + i % 3, bb = Math.floor(i / 3); sf(a, bb, bit); sf(bb, a, bit); } }
    // codewords
    var idx = 0;
    for (var right = size - 1; right >= 1; right -= 2) {
      if (right == 6) right = 5;
      for (var vert = 0; vert < size; vert++) for (j = 0; j < 2; j++) {
        var x = right - j, up = ((right + 1) & 2) == 0, y = up ? size - 1 - vert : vert;
        if (!F[y][x] && idx < cw.length * 8) { M[y][x] = ((cw[idx >>> 3] >>> (7 - (idx & 7))) & 1) != 0; idx++; }
      }
    }
    function applyMask(m) {
      for (var y = 0; y < size; y++) for (var x = 0; x < size; x++) {
        if (F[y][x]) continue; var inv;
        switch (m) { case 0: inv = (x + y) % 2 == 0; break; case 1: inv = y % 2 == 0; break; case 2: inv = x % 3 == 0; break; case 3: inv = (x + y) % 3 == 0; break;
          case 4: inv = (Math.floor(x / 3) + Math.floor(y / 2)) % 2 == 0; break; case 5: inv = x * y % 2 + x * y % 3 == 0; break;
          case 6: inv = (x * y % 2 + x * y % 3) % 2 == 0; break; default: inv = ((x + y) % 2 + x * y % 3) % 2 == 0; }
        if (inv) M[y][x] = !M[y][x];
      }
    }
    function penalty() {
      var s = 0, dark = 0;
      for (var y = 0; y < size; y++) { var run = 1; for (var x = 0; x < size; x++) { if (M[y][x]) dark++; if (x > 0) { if (M[y][x] == M[y][x - 1]) { run++; if (run == 5) s += 3; else if (run > 5) s++; } else run = 1; } } }
      for (var x2 = 0; x2 < size; x2++) { var run2 = 1; for (var y2 = 1; y2 < size; y2++) { if (M[y2][x2] == M[y2 - 1][x2]) { run2++; if (run2 == 5) s += 3; else if (run2 > 5) s++; } else run2 = 1; } }
      for (y = 0; y < size - 1; y++) for (x = 0; x < size - 1; x++) { var c = M[y][x]; if (c == M[y][x + 1] && c == M[y + 1][x] && c == M[y + 1][x + 1]) s += 3; }
      s += Math.floor(Math.abs(dark * 20 - size * size * 10) / (size * size)) * 10;
      return s;
    }
    var best = 0, bestP = Infinity;
    for (var m = 0; m < 8; m++) { applyMask(m); drawFormat(m); var pp = penalty(); if (pp < bestP) { bestP = pp; best = m; } applyMask(m); }
    if (forceMask !== undefined) best = forceMask; applyMask(best); drawFormat(best);
    return M;
  }
  function svg(text) {
    var bytes = Array.from(new TextEncoder().encode(text));
    var M = encode(bytes), n = M.length, q = 4, d = '';
    for (var y = 0; y < n; y++) for (var x = 0; x < n; x++) if (M[y][x]) d += 'M' + (x + q) + ',' + (y + q) + 'h1v1h-1z';
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ' + (n + 2 * q) + ' ' + (n + 2 * q) + '" shape-rendering="crispEdges"><rect width="100%" height="100%" fill="#fff"/><path d="' + d + '" fill="#000"/></svg>';
  }
  return { encode: encode, svg: svg };
})();
