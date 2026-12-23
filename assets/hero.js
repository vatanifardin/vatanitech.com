// The hero "sculpture": a few thousand points of light that gather into
// the Vatani Tech mark, a slowly turning Earth (real coastlines, from
// PetroGram's own map), an oil drop and a shape for each of the other apps:
// crystals, a ring of dominoes round the world, a line of falling dominoes,
// an anchor, a shield with a crescent and a star, an open book under a
// cross and one under a star, crossed sabres on a shield, the Flame Towers
// of Baku. Plain canvas, no libraries.
// It pauses off screen and stays still for people who prefer less motion.
(function () {
  const cv = document.getElementById('sculpture');
  if (!cv) return;
  const ctx = cv.getContext('2d');
  const still = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const names = (cv.dataset.shapes || 'mark,globe,drop').split(',');
  const cap = document.getElementById('sculpture-cap');
  const LAND = window.VL_LAND || [];

  // A small repeatable random generator, so the shapes look the same each visit.
  let seed = 20261121;
  const rnd = () => {
    seed |= 0; seed = (seed + 0x6D2B79F5) | 0;
    let t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };

  const small = Math.min(window.innerWidth, window.innerHeight) < 700;
  const stride = small ? 2 : 1;
  const L = names.includes('globe') ? Math.floor(LAND.length / 2 / stride) : (small ? 1300 : 2400);
  const A = small ? 260 : 460;          // "ambient" points: ring, dust, ripples
  const N = L + A;

  // Each shape: positions (x, y, z), colour (0 white .. 1 teal), brightness, size.
  function blank() {
    return { p: new Float32Array(N * 3), c: new Float32Array(N), a: new Float32Array(N), s: new Float32Array(N) };
  }
  function set(sh, i, x, y, z, c, a, s) {
    sh.p[i * 3] = x; sh.p[i * 3 + 1] = y; sh.p[i * 3 + 2] = z;
    sh.c[i] = c; sh.a[i] = a; sh.s[i] = s;
  }

  function makeMark() {
    const sh = blank();
    // The logo's two strokes, in its own 120 x 100 drawing units.
    const segs = [
      [15, 15, 60, 85, 11, 0], [60, 85, 105, 15, 11, 0],
      [35, 15, 60, 55, 9, 1], [60, 55, 85, 15, 9, 1],
    ];
    const weight = segs.map((s) => Math.hypot(s[2] - s[0], s[3] - s[1]) * s[4]);
    const total = weight.reduce((x, y) => x + y, 0);
    let i = 0;
    segs.forEach((s, k) => {
      const n = k === segs.length - 1 ? L - i : Math.round(L * weight[k] / total);
      const dx = s[2] - s[0], dy = s[3] - s[1], len = Math.hypot(dx, dy);
      const nx = -dy / len, ny = dx / len;
      for (let j = 0; j < n && i < L; j++, i++) {
        const t = rnd(), off = (rnd() - 0.5) * s[4];
        const px = s[0] + dx * t + nx * off, py = s[1] + dy * t + ny * off;
        set(sh, i, (px - 60) / 44, -(py - 50) / 44, (rnd() - 0.5) * 0.16,
          s[5] ? 1 : 0, 1, 1.12);
      }
    });
    for (; i < N; i++) {                 // dust drifting around the mark
      const r = 1.5 + rnd() * 0.9, u = rnd() * 2 - 1, th = rnd() * 6.283;
      const q = Math.sqrt(1 - u * u);
      set(sh, i, r * q * Math.cos(th), r * u * 0.8, r * q * Math.sin(th), rnd() < 0.3 ? 1 : 0, 0.28, 0.8);
    }
    return sh;
  }

  function makeGlobe() {
    const sh = blank();
    for (let i = 0; i < L; i++) {
      const lon = LAND[i * stride * 2] / 10 * Math.PI / 180;
      const lat = LAND[i * stride * 2 + 1] / 10 * Math.PI / 180;
      const hot = rnd() < 0.035;         // a few bright teal points
      set(sh, i, Math.cos(lat) * Math.sin(lon), Math.sin(lat), Math.cos(lat) * Math.cos(lon),
        hot ? 1 : 0.12, hot ? 1 : 0.9, hot ? 2.1 : 1);
    }
    for (let i = L; i < N; i++) {        // a thin ring around the Earth
      const th = (i - L) / A * 6.283, r = 1.42 + (rnd() - 0.5) * 0.05;
      set(sh, i, r * Math.cos(th), (rnd() - 0.5) * 0.02, r * Math.sin(th), 1, 0.5, 0.8);
    }
    return sh;
  }

  function makeDrop() {
    const sh = blank();
    for (let i = 0; i < L; i++) {
      const u = rnd(), t = Math.PI * Math.pow(u, 0.82), ph = rnd() * 6.283;
      const r = 1.18 * Math.sin(t) * Math.pow(Math.sin(t / 2), 1.5);
      set(sh, i, r * Math.cos(ph), 1.12 * Math.cos(t) + 0.12, r * Math.sin(ph),
        0.35 + 0.65 * u, 0.9, 1);
    }
    for (let i = L; i < N; i++) {        // ripples under the drop
      const ring = (i - L) % 4, th = rnd() * 6.283, r = 0.5 + ring * 0.33 + (rnd() - 0.5) * 0.03;
      set(sh, i, r * Math.cos(th), -1.2, r * Math.sin(th), 1, 0.9 - ring * 0.17, 0.9);
    }
    return sh;
  }

  function makeNebula() {
    const sh = blank();
    for (let i = 0; i < N; i++) {
      const r = 1.2 + rnd() * 2.6, u = rnd() * 2 - 1, th = rnd() * 6.283, q = Math.sqrt(1 - u * u);
      set(sh, i, r * q * Math.cos(th), r * u, r * q * Math.sin(th), rnd() < 0.4 ? 1 : 0, 0.25, 0.8);
    }
    return sh;
  }

  // A cluster of crystals (OreGram): six-sided columns with pointed tips.
  function makeCrystal() {
    const sh = blank();
    // each: foot (x, z), radius, height of the column, height of the tip, lean (z, x)
    const cols = [[0, 0, 0.36, 1.25, 0.5, 0, 0], [-0.5, 0.12, 0.25, 0.7, 0.36, 0.5, 0.12], [0.46, -0.1, 0.27, 0.82, 0.38, -0.42, -0.16],
      [0.12, 0.42, 0.2, 0.46, 0.3, -0.12, 0.55], [-0.2, -0.42, 0.18, 0.4, 0.28, 0.2, -0.5]];
    const share = [0.42, 0.18, 0.2, 0.1, 0.1];
    let i = 0;
    cols.forEach((c, k) => {
      const n = k === cols.length - 1 ? L - i : Math.round(L * share[k]);
      const cz = Math.cos(c[5]), sz = Math.sin(c[5]), cx2 = Math.cos(c[6]), sx = Math.sin(c[6]);
      for (let j = 0; j < n && i < L; j++, i++) {
        const side = Math.floor(rnd() * 6), a0 = side * 1.0472, a1 = a0 + 1.0472;
        const edge = rnd() < 0.5;                 // half of the points sit on the edges, so the facets read
        let f = edge ? (rnd() < 0.5 ? 0 : 1) : rnd(), x, y, z, tip = rnd() < 0.3;
        const bx = Math.cos(a0) + (Math.cos(a1) - Math.cos(a0)) * f, bz = Math.sin(a0) + (Math.sin(a1) - Math.sin(a0)) * f;
        if (tip) { const v = edge && rnd() < 0.3 ? 0 : rnd(); x = bx * c[2] * (1 - v); z = bz * c[2] * (1 - v); y = c[3] + c[4] * v; }
        else { x = bx * c[2]; z = bz * c[2]; y = (edge && rnd() < 0.25 ? 1 : rnd()) * c[3]; }
        const x1 = x * cz - y * sz, y1 = x * sz + y * cz;        // lean the column
        const y2 = y1 * cx2 - z * sx, z2 = y1 * sx + z * cx2;
        const hot = rnd() < 0.03;
        set(sh, i, x1 + c[0], y2 - 0.85, z2 + c[1], hot ? 1 : (edge ? 0.75 : 0.3 + 0.4 * (y / (c[3] + c[4]))), hot ? 1 : (edge ? 0.95 : 0.6), hot ? 2 : 1);
      }
    });
    for (; i < N; i++) {                   // the ground the crystals grow from
      const th = rnd() * 6.283, r = Math.sqrt(rnd()) * 1.25;
      set(sh, i, r * Math.cos(th), -0.87 + (rnd() - 0.5) * 0.05, r * Math.sin(th), rnd() < 0.5 ? 1 : 0.2, 0.75 - r * 0.4, 0.85);
    }
    return sh;
  }

  // An anchor over rings of water (MarineGram).
  function makeAnchor() {
    const sh = blank();
    for (let i = 0; i < L; i++) {
      const u = rnd(), zz = (rnd() - 0.5) * 0.12, w = (rnd() - 0.5) * 0.09;
      let x, y, c = 0.3, a = 0.9, s = 1;
      if (u < 0.1) {                         // the ring at the top
        const th = rnd() * 6.283, r = 0.17 + w * 0.6; x = r * Math.cos(th); y = 1.05 + r * Math.sin(th); c = 0.85;
      } else if (u < 0.34) {                 // the shank
        x = w; y = -1.05 + rnd() * 1.93;
      } else if (u < 0.46) {                 // the stock (cross bar)
        x = (rnd() * 2 - 1) * 0.5; y = 0.62 + w * 0.8;
      } else if (u < 0.8) {                  // the two arms: an arc
        const th = (200 + rnd() * 140) * Math.PI / 180, r = 0.8 + w; x = r * Math.cos(th); y = -0.25 + r * Math.sin(th);
      } else {                               // the flukes: a triangle at each end
        let p = rnd(), q = rnd(); if (p + q > 1) { p = 1 - p; q = 1 - q; }
        const sgn = u < 0.9 ? -1 : 1;
        x = sgn * (0.93 + p * (0.55 - 0.93) + q * (0.86 - 0.93)); y = -0.18 + p * (-0.44 + 0.18) + q * (-0.7 + 0.18);
        c = 0.9; a = 1;
      }
      set(sh, i, x, y + 0.08, zz, c, a, s);
    }
    for (let i = L; i < N; i++) {           // rings of water under it
      const ring = (i - L) % 4, th = rnd() * 6.283, r = 0.55 + ring * 0.34 + (rnd() - 0.5) * 0.03;
      set(sh, i, r * Math.cos(th), -1.15, r * Math.sin(th), 1, 0.85 - ring * 0.16, 0.9);
    }
    return sh;
  }

  // The app's icon (Quran Guardians, since 28 November 2026): an
  // arch-topped shield with a crescent and an eight-point star. Measured in
  // the icon's own 1024 units (tool/make_icon.py in the app's repository),
  // centred on the shield, which is 806 units tall.
  function makeShield() {
    const sh = blank();
    const X = (v) => (v - 512) / 360, Y = (v) => -(v - 531) / 360;
    // The outline as a closed line of points: a curve up to the tip on each
    // side, the straight sides, and two curves down to the point below.
    const pts = [];
    const cubic = (p, q, r, e) => {
      for (let k = 0; k < 40; k++) {
        const t = k / 40, m = 1 - t, A = m * m * m, B = 3 * m * m * t, C = 3 * m * t * t, D = t * t * t;
        pts.push([A * p[0] + B * q[0] + C * r[0] + D * e[0], A * p[1] + B * q[1] + C * r[1] + D * e[1]]);
      }
    };
    const quad = (p, q, e) => {
      for (let k = 0; k < 40; k++) {
        const t = k / 40, m = 1 - t;
        pts.push([m * m * p[0] + 2 * m * t * q[0] + t * t * e[0], m * m * p[1] + 2 * m * t * q[1] + t * t * e[1]]);
      }
    };
    const line = (p, e) => { for (let k = 0; k < 20; k++) pts.push([p[0] + (e[0] - p[0]) * k / 20, p[1] + (e[1] - p[1]) * k / 20]); };
    cubic([512, 128], [563, 218], [666, 256], [819, 269]);
    line([819, 269], [819, 563]);
    quad([819, 563], [819, 806], [512, 934]);
    quad([512, 934], [205, 806], [205, 563]);
    line([205, 563], [205, 269]);
    cubic([205, 269], [358, 256], [461, 218], [512, 128]);
    const n = pts.length, len = [0];
    for (let k = 0; k < n; k++) { const p = pts[k], q = pts[(k + 1) % n]; len.push(len[k] + Math.hypot(q[0] - p[0], q[1] - p[1])); }
    const along = () => {                    // a point anywhere on the outline, and the way it runs there
      const d = rnd() * len[n];
      let lo = 0, hi = n;
      while (hi - lo > 1) { const mid = (lo + hi) >> 1; if (len[mid] <= d) lo = mid; else hi = mid; }
      const p = pts[lo], q = pts[(lo + 1) % n], f = (d - len[lo]) / ((len[lo + 1] - len[lo]) || 1);
      return [p[0] + (q[0] - p[0]) * f, p[1] + (q[1] - p[1]) * f, q[0] - p[0], q[1] - p[1]];
    };
    const inside = (x, y) => {               // within the outline
      let c = false;
      for (let k = 0, m = n - 1; k < n; m = k++) {
        const p = pts[k], q = pts[m];
        if ((p[1] > y) !== (q[1] > y) && x < (q[0] - p[0]) * (y - p[1]) / (q[1] - p[1]) + p[0]) c = !c;
      }
      return c;
    };
    // The crescent: a disc of radius 172 at (492, 575), less one of 142 whose
    // centre lies 62 away, up and to the right (40 degrees). The star: two
    // squares at (563, 516), one turned 45 degrees; 84 on the icon, 104 here,
    // as among the dots a smaller one shows only as a round patch. Its points
    // lie at TIP from its centre, the notches between them at NOTCH.
    const cx = 492 + 62 * Math.cos(40 * Math.PI / 180), cy = 575 - 62 * Math.sin(40 * Math.PI / 180);
    const HALF = 52, TIP = HALF * Math.SQRT2, NOTCH = HALF * Math.hypot(1, Math.SQRT2 - 1);
    for (let i = 0; i < L; i++) {
      const u = rnd();
      let x, y, z, c = 0.3, a = 0.9, s = 1;
      if (u < 0.46) {                        // the outline: a band 45 units wide, a front and a back layer
        const q = along(), k = Math.hypot(q[2], q[3]) || 1, off = (rnd() - 0.5) * 45, back = rnd() < 0.3;
        x = q[0] - q[3] / k * off; y = q[1] + q[2] / k * off; z = back ? -0.06 : 0.04; a = back ? 0.55 : 0.95;
      } else if (u < 0.6) {                  // the face of the shield, faint
        do { x = 205 + rnd() * 614; y = 128 + rnd() * 806; } while (!inside(x, y));
        z = 0; c = 0.15; a = 0.3; s = 0.9;
      } else if (u < 0.88) {                 // the crescent
        do { const th = rnd() * 6.283, r = Math.sqrt(rnd()) * 172; x = 492 + r * Math.cos(th); y = 575 + r * Math.sin(th); }
        while (Math.hypot(x - cx, y - cy) < 142);
        z = 0.1; c = 1; a = 1;
      } else {                               // the star: its outline clear, its inside softer
        let dx, dy;
        if (rnd() < 0.65) {                  // on the outline: 16 corners, the 8 points and the notches between
          const v = (j) => { const r = j % 2 ? NOTCH : TIP, th = j * Math.PI / 8; return [r * Math.cos(th), r * Math.sin(th)]; };
          const k = Math.floor(rnd() * 16), p = v(k), q = v(k + 1), f = rnd(), off = (rnd() - 0.5) * 8;
          const ex = q[0] - p[0], ey = q[1] - p[1], el = Math.hypot(ex, ey);
          dx = p[0] + ex * f - ey / el * off; dy = p[1] + ey * f + ex / el * off; a = 1;
        } else {
          do { dx = (rnd() - 0.5) * 2 * TIP; dy = (rnd() - 0.5) * 2 * TIP; }
          while (Math.max(Math.abs(dx), Math.abs(dy)) > HALF && Math.max(Math.abs(dx + dy), Math.abs(dx - dy)) > HALF * Math.SQRT2);
          a = 0.55;
        }
        x = 563 + dx; y = 516 + dy; z = 0.1; c = 1; s = rnd() < 0.12 ? 1.9 : 1.1;
      }
      set(sh, i, X(x), Y(y), z + (rnd() - 0.5) * 0.03, c, a, s);
    }
    for (let i = L; i < N; i++) {           // stars around it
      const r = 1.5 + rnd() * 1.0, u = rnd() * 2 - 1, th = rnd() * 6.283, q = Math.sqrt(1 - u * u), hot = rnd() < 0.06;
      set(sh, i, r * q * Math.cos(th), r * u * 0.85, r * q * Math.sin(th), hot ? 1 : 0, hot ? 0.9 : 0.26, hot ? 1.7 : 0.8);
    }
    return sh;
  }

  // Helpers of the four shapes below: a point on a line between two points
  // (w: how thick), stars all round, and rings on the ground.
  const onLine = (p, q, w) => {
    const f = rnd(), dx = q[0] - p[0], dy = q[1] - p[1], l = Math.hypot(dx, dy) || 1, off = (rnd() - 0.5) * w;
    return [p[0] + dx * f - dy / l * off, p[1] + dy * f + dx / l * off];
  };
  function dust(sh) {
    for (let i = L; i < N; i++) {
      const r = 1.6 + rnd() * 0.9, u = rnd() * 2 - 1, th = rnd() * 6.283, q = Math.sqrt(1 - u * u);
      set(sh, i, r * q * Math.cos(th), r * u * 0.8, r * q * Math.sin(th), rnd() < 0.3 ? 1 : 0, 0.26, 0.8);
    }
    return sh;
  }

  // An open book with a sign standing over it: a cross (Bible Guardians) or
  // a six-pointed star (Torah Guardians), as on the apps' icons.
  function makeBook(sign) {
    const sh = blank();
    const page = (q) => 0.2 * Math.sin(Math.PI * Math.pow(q, 0.72));     // the curve of a page, from the spine out
    const star = [0, 1].map((k) => [0, 1, 2].map((j) => {
      const th = (90 + 180 * k + 120 * j) * Math.PI / 180; return [0.47 * Math.cos(th), 0.62 + 0.47 * Math.sin(th)];
    }));
    for (let i = 0; i < L; i++) {
      const u = rnd();
      let x, y, z, c = 0.3, a = 0.9, s = 1;
      if (u < 0.62) {                        // the book: two pages lying open
        const v = rnd(), side = rnd() < 0.5 ? -1 : 1;
        let q = rnd(), d = rnd() * 2 - 1;
        if (v < 0.3) d = rnd() < 0.5 ? -1 : 1;                       // the top and the bottom edges
        else if (v < 0.42) q = 1;                                    // the outer edges
        else if (v < 0.48) q = 0;                                    // the spine
        else if (v < 0.86) { q = 0.14 + q * 0.72; d = -0.72 + Math.floor(rnd() * 8) * 0.205; c = 0.65; a = 0.6; }   // lines of writing
        else { a = 0.3; c = 0.15; }
        x = side * q * 1.2; z = d * 0.78; y = -0.72 + page(q) + (v < 0.42 && rnd() < 0.35 ? -0.07 : 0);
      } else if (sign === 'cross') {
        const up = rnd() < 0.62, p = up ? onLine([0, -0.02], [0, 1.24], 0.15) : onLine([-0.4, 0.84], [0.4, 0.84], 0.15);
        x = p[0]; y = p[1]; z = (rnd() - 0.5) * 0.12; c = 1; a = 1; s = rnd() < 0.06 ? 1.8 : 1.1;
      } else {
        const tri = star[rnd() < 0.5 ? 0 : 1], k = Math.floor(rnd() * 3), p = onLine(tri[k], tri[(k + 1) % 3], 0.07);
        x = p[0]; y = p[1]; z = (rnd() - 0.5) * 0.1; c = 1; a = 1; s = rnd() < 0.08 ? 1.8 : 1.1;
      }
      set(sh, i, x, y, z, c, a, s);
    }
    return dust(sh);
  }

  // Two curved sabres crossed over a round shield (Oghuz Legends).
  function makeSabres() {
    const sh = blank();
    for (let i = 0; i < L; i++) {
      const u = rnd();
      let x, y, z = 0, c = 0.3, a = 0.9, s = 1;
      if (u < 0.5) {                         // the shield, a little domed
        const v = rnd(), th = rnd() * 6.283;
        let r = 0.86 + (rnd() - 0.5) * 0.05;
        if (v > 0.8) { r = Math.sqrt(rnd()) * 0.16; c = 1; }                          // the boss
        else if (v > 0.6) { r = 0.5 + (rnd() - 0.5) * 0.025; c = 0.7; a = 0.7; }
        else if (v > 0.42) { r = Math.sqrt(rnd()) * 0.84; a = 0.28; c = 0.15; }
        x = r * Math.cos(th); y = r * Math.sin(th); z = 0.22 * (1 - r * r) - 0.14;
        if (v > 0.5 && v <= 0.6) {           // eight studs near the rim
          const k = Math.floor(rnd() * 8) * Math.PI / 4, e = Math.sqrt(rnd()) * 0.045;
          x = 0.68 * Math.cos(k) + e * Math.cos(th); y = 0.68 * Math.sin(k) + e * Math.sin(th); c = 1; a = 1; s = 1.2;
        }
      } else {
        const side = u < 0.75 ? 1 : -1, q = rnd();
        if (q < 0.84) {                      // the blade: an arc that narrows to its point
          const f = rnd(), wd = 0.1 * (1 - Math.pow(f, 3)) + 0.012, th = -0.35 + f * 1.05;
          const r = 1.95 + (rnd() < 0.55 ? (rnd() < 0.5 ? -0.5 : 0.5) : rnd() - 0.5) * wd;
          x = r * Math.cos(th) - 1.72; y = r * Math.sin(th) - 0.12; c = 0.12; a = 1;
        } else if (q < 0.93) {               // the grip
          const p = onLine([0.1, -0.79], [0.02, -1.12], 0.07); x = p[0]; y = p[1]; c = 1; a = 1;
        } else {                             // the guard
          const p = onLine([-0.08, -0.74], [0.3, -0.84], 0.05); x = p[0]; y = p[1]; c = 1; a = 1; s = 1.2;
        }
        const k = 0.42, ct = Math.cos(k), st = Math.sin(k), x1 = x * ct - y * st - 0.12, y1 = x * st + y * ct;   // leaning over the shield
        x = -side * (x1 + 0.12) * 1.05; y = y1 * 1.05 + 0.02; z = 0.2 + side * 0.05;
      }
      set(sh, i, x, y, z + (rnd() - 0.5) * 0.02, c, a, s);
    }
    return dust(sh);
  }

  // The three Flame Towers of Baku with a road running up to them (Azphalt).
  function makeTowers() {
    const sh = blank();
    // each: foot (x, z), height, half width, which way its tip leans
    const T3 = [[0.02, -0.42, 1.78, 0.25, 1], [-0.56, -0.1, 1.46, 0.23, 1], [0.56, -0.06, 1.36, 0.22, -1]];
    const YF = -0.62;
    for (let i = 0; i < L; i++) {
      const u = rnd();
      let x, y = YF, z, c = 0.3, a = 0.9, s = 1;
      if (u < 0.76) {
        const k = T3[u < 0.3 ? 0 : u < 0.54 ? 1 : 2];
        let h = rnd(), th = rnd() * 6.283;
        const v = rnd();
        if (v < 0.42) h = Math.floor(rnd() * 15) / 15;               // the floors
        else if (v < 0.76) th = Math.floor(rnd() * 4) * 1.5708 + 0.4;      // the edges
        const wd = k[3] * Math.pow(Math.max(0, 1 - h), 0.55) * (1 + 0.42 * Math.sin(Math.PI * Math.min(1, h * 1.25)));
        x = k[0] + wd * Math.cos(th) + k[4] * 0.16 * h * h; z = k[1] + wd * 0.72 * Math.sin(th); y = YF + h * k[2];
        c = 0.25 + 0.75 * h; a = v < 0.76 ? 1 : 0.5; s = h > 0.95 ? 1.7 : 1;
      } else {                               // the road: its two edges and the marks in the middle
        const f = rnd(), v = rnd(), bend = 0.5 * Math.pow(f, 2) - 0.12;
        z = 0.2 + f;
        const half = 0.2;
        if (v < 0.62) { x = bend + (rnd() < 0.5 ? -half : half); c = 0.15; }
        else { x = bend; z = 0.2 + (Math.floor(rnd() * 7) + rnd() * 0.5) / 7; x = 0.5 * Math.pow(z - 0.2, 2) - 0.12; c = 1; a = 1; s = 1.2; }
        x += (rnd() - 0.5) * 0.02;
      }
      set(sh, i, x, y, z, c, a, s);
    }
    for (let i = L; i < N; i++) {           // the lights of the city around
      const th = rnd() * 6.283, r = 0.5 + Math.sqrt(rnd()) * 1.0, hot = rnd() < 0.12;
      set(sh, i, r * Math.cos(th), YF + (rnd() < 0.3 ? rnd() * 0.16 : 0), r * Math.sin(th), hot ? 1 : 0.2, hot ? 0.95 : 0.55 - r * 0.2, hot ? 1.7 : 0.85);
    }
    return sh;
  }

  // Dominoes. A point of one tile with a and b pips, in the tile's own units:
  // across -0.5 .. 0.5, along 0 .. 2 (two squares), on the side with the pips
  // (-1) or on the blank side (1). Returns [across, along, side, colour, brightness, size].
  const d6 = 0.27, PIP = [[], [[0, 0]], [[-d6, d6], [d6, -d6]], [[-d6, d6], [0, 0], [d6, -d6]],
    [[-d6, -d6], [d6, -d6], [-d6, d6], [d6, d6]], [[-d6, -d6], [d6, -d6], [0, 0], [-d6, d6], [d6, d6]],
    [[-d6, -d6], [d6, -d6], [-d6, 0], [d6, 0], [-d6, d6], [d6, d6]]];
  function tilePoint(a, b) {
    const q = rnd(), pips = PIP[a].map((p) => [p[0], p[1] + 0.5]).concat(PIP[b].map((p) => [p[0], p[1] + 1.5]));
    if (q < 0.3 && pips.length) {
      const p = pips[Math.floor(rnd() * pips.length)], th = rnd() * 6.283, r = Math.sqrt(rnd()) * 0.09;
      return [p[0] + r * Math.cos(th), p[1] + r * Math.sin(th), -1, 1, 1, 1.25];
    }
    if (q < 0.38) return [(rnd() - 0.5) * 0.76, 1, -1, 0.35, 0.6, 1];          // the line between the halves
    const back = q > 0.84, e = rnd() * 6;                                         // the edge of the tile
    const p = e < 1 ? [e - 0.5, 0] : e < 3 ? [0.5, e - 1] : e < 4 ? [3.5 - e, 2] : [-0.5, 6 - e];
    return [p[0], p[1], back ? 1 : -1, back ? 0.1 : 0.2, back ? 0.45 : 0.85, 1];
  }
  const pairs = (n) => {                  // n tiles, each matching the next, as in a game
    const v = Array.from({ length: n + 1 }, () => Math.floor(rnd() * 7));
    return v.slice(0, n).map((x, k) => [x, v[k + 1]]);
  };

  // A line of standing dominoes running away from us (Domino Freedom): the
  // nearest have already fallen and the wave runs on.
  function makeChain() {
    const sh = blank();
    const YF = -0.1, W = 0.32, T = 0.08, n = 9, tiles = pairs(n);
    // places along a gentle curve, the same distance apart
    const pts = [], at = (q) => [-0.95 + 2.1 * q, 0.95 - 1.9 * q + 0.18 * Math.sin(q * 6.283)];
    let len = 0, prev = at(0); const step = [];
    for (let k = 1; k <= 400; k++) { const p = at(k / 400); len += Math.hypot(p[0] - prev[0], p[1] - prev[1]); step.push([len, k / 400]); prev = p; }
    for (let k = 0; k < n; k++) {
      const want = (k + 0.5) / n * len, q = step.find((s) => s[0] >= want)[1];
      const p = at(q), p2 = at(Math.min(1, q + 0.004)), dl = Math.hypot(p2[0] - p[0], p2[1] - p[1]) || 1;
      pts.push([p[0], p[1], (p2[0] - p[0]) / dl, (p2[1] - p[1]) / dl]);
    }
    const tilt = [58, 58, 58, 42, 22, 6].map((x) => x * Math.PI / 180);
    let i = 0;
    for (let k = 0; k < n; k++) {
      const m = k === n - 1 ? L - i : Math.floor(L / n), [bx, bz, dx, dz] = pts[k];
      const th = tilt[k] || 0, ct = Math.cos(th), st = Math.sin(th);
      for (let j = 0; j < m && i < L; j++, i++) {
        const [cu, cv2, side, c, a, s] = tilePoint(tiles[k][0], tiles[k][1]);
        const v = cv2 * W, e = side * T / 2;          // up the tile, and through it
        const fwd = e * ct + v * st, up = v * ct - e * st;
        set(sh, i, bx - dz * cu * W + dx * fwd, YF + up, bz + dx * cu * W + dz * fwd, c, a, s);
      }
    }
    for (; i < N; i++) {                    // the floor
      const t2 = rnd() * 6.283, r = Math.sqrt(rnd()) * 1.45;
      set(sh, i, r * Math.cos(t2), YF - 0.01, r * Math.sin(t2), rnd() < 0.4 ? 1 : 0.2, 0.6 - r * 0.3, 0.85);
    }
    return sh;
  }

  // A chain of dominoes lying round the world like a ring (Domino Global).
  function makeBelt() {
    const sh = blank();
    const RS = 0.8, RB = 1.16, W = 0.29, T = 0.07, n = 12, tiles = pairs(n);
    tiles[n - 1][1] = tiles[0][0];            // the ring closes: the last tile matches the first
    const globe = Math.floor(L * 0.32);
    let i = 0;
    for (; i < globe; i++) {                  // the Earth as a net of meridians and parallels
      let lat, lon;
      if (rnd() < 0.55) { lon = Math.floor(rnd() * 12) * Math.PI / 6; lat = (rnd() - 0.5) * Math.PI; }
      else { lat = (Math.floor(rnd() * 5) - 2) * Math.PI / 6; lon = rnd() * 6.283; }
      set(sh, i, RS * Math.cos(lat) * Math.sin(lon), RS * Math.sin(lat), RS * Math.cos(lat) * Math.cos(lon), 0.3, 0.7, 1);
    }
    for (let k = 0; k < 16; k++, i++) {       // players, here and there
      const lat = (rnd() - 0.5) * 2.2, lon = rnd() * 6.283;
      set(sh, i, RS * Math.cos(lat) * Math.sin(lon), RS * Math.sin(lat), RS * Math.cos(lat) * Math.cos(lon), 1, 1, 2.1);
    }
    const per = Math.floor((L - i) / n);
    for (let k = 0; k < n; k++) {
      const ph = k / n * 6.283, rx = Math.cos(ph), rz = Math.sin(ph), m = k === n - 1 ? L - i : per;
      for (let j = 0; j < m && i < L; j++, i++) {
        const [cu, cv2, side, c, a, s] = tilePoint(tiles[k][0], tiles[k][1]);
        const rr = RB + cu * W, along = (cv2 - 1) * W;   // across = outward, along = round the ring
        set(sh, i, rr * rx - along * rz, -side * T / 2, rr * rz + along * rx, c, a, s);
      }
    }
    for (let k = 0; k < L; k++) sh.p[k * 3 + 1] += 0.12;   // a little higher: the near side of the ring looks bigger
    for (; i < N; i++) {                      // dust drifting around
      const r = 1.6 + rnd() * 0.9, u = rnd() * 2 - 1, th = rnd() * 6.283, q = Math.sqrt(1 - u * u);
      set(sh, i, r * q * Math.cos(th), r * u * 0.8, r * q * Math.sin(th), rnd() < 0.3 ? 1 : 0, 0.26, 0.8);
    }
    return sh;
  }

  const makers = { mark: makeMark, globe: makeGlobe, drop: makeDrop, crystal: makeCrystal, anchor: makeAnchor, shield: makeShield,
    chain: makeChain, belt: makeBelt, cross: () => makeBook('cross'), star: () => makeBook('star'), sabres: makeSabres, towers: makeTowers };
  const spin = {                          // how each shape turns: [y, z, x] angles
    mark: (t) => [Math.sin(t * 0.45) * 0.42, 0, Math.sin(t * 0.31) * 0.07],
    // The Earth starts facing the Caspian and turns toward the Atlantic.
    globe: (t, local) => [-1.25 + local * 0.2, 0.3, 0.2],
    drop: (t) => [t * 0.42, 0, 0.16],
    crystal: (t) => [t * 0.36, 0, 0.2],
    anchor: (t) => [Math.sin(t * 0.38) * 0.75, Math.sin(t * 0.5) * 0.05, 0.14],
    shield: (t) => [Math.sin(t * 0.33) * 0.42, 0, 0.05 + Math.sin(t * 0.27) * 0.05],
    cross: (t) => [Math.sin(t * 0.36) * 0.55, 0, 0.3],
    star: (t) => [Math.sin(t * 0.36) * 0.55, 0, 0.3],
    sabres: (t) => [Math.sin(t * 0.4) * 0.6, Math.sin(t * 0.27) * 0.05, 0.06],
    towers: (t) => [Math.sin(t * 0.32) * 0.6, 0, 0.24],
    chain: (t) => [Math.sin(t * 0.3) * 0.35, 0, 0.3],
    belt: (t) => [t * 0.3, 0.25, 0.55],
    nebula: (t) => [t * 0.1, 0, 0.2],
  };
  // Each picture takes MORPH seconds to form, then stays (turning) for its
  // own time here before the next one forms.
  const MORPH = 2.6;
  const hold = { mark: 4.6, globe: 9, drop: 5.2, crystal: 8, anchor: 8, shield: 8, chain: 8, belt: 8, cross: 8, star: 8, sabres: 8, towers: 8 };
  // A page may give every picture the same time instead, in seconds, its
  // forming included (data-each; the home page: 5, owner, 29 November 2026).
  // Each then stays for what is left of that time.
  const each = Number(cv.dataset.each) || 0;
  const holdOf = (name) => (each > 0 ? Math.max(0, each - MORPH) : hold[name]);
  // Captions: number, text and, where given, the language of the text. The
  // page hands them over in its own language (see build.py).
  let captions = {
    mark: ['01', 'Vatani Tech', 'en'],
    globe: ['02', 'Anywhere on Earth, offline'],
    drop: ['03', 'PetroGram · oil & gas'],
  };
  try { captions = JSON.parse(cv.dataset.captions) || captions; } catch (e) { /* keep the English ones */ }
  // The wide shapes are drawn a little smaller: turning, they would reach
  // past the right edge of the screen on laptops (the picture sits partly
  // off screen there). Measured with sim/bounds.js: at most 1.26 R either side.
  const SIZE = { belt: 0.88, cross: 0.88, star: 0.88 };
  const sized = (n, sh) => {
    const k = SIZE[n] || 1;
    for (let i = 0; i < L * 3 && k !== 1; i++) sh.p[i] *= k;    // the shape, not the dust around it
    return sh;
  };
  // Only the pictures this script knows. A page the browser kept from before
  // a picture was renamed (Quran Guardians' 'arch', now 'shield', 29 November
  // 2026) may still ask for the old name: that picture is left out, and the
  // rest still show.
  const known = names.filter((n) => makers[n]);
  const shapes = (known.length ? known : ['mark']).map((n) => ({ name: n, data: sized(n, makers[n]()) }));
  const nebula = { name: 'nebula', data: makeNebula() };

  // Per-point timing and a sideways swing, so points flow instead of sliding.
  const delay = new Float32Array(N), swing = new Float32Array(N * 3);
  for (let i = 0; i < N; i++) {
    delay[i] = rnd() * 0.38;
    swing[i * 3] = rnd() - 0.5; swing[i * 3 + 1] = rnd() - 0.5; swing[i * 3 + 2] = rnd() - 0.5;
  }

  // Colour table: 6 tints x 12 brightness steps (no text is built per point).
  // The page's accent colour (teal; an app's page may set its own in --acc).
  const ACC = (getComputedStyle(document.body).getPropertyValue('--acc') || '').split(',').map(Number);
  const tint = ACC.length === 3 && ACC.every((n) => n >= 0) && ACC.join() !== '44,196,184' ? ACC : [44, 212, 200];
  // A shape may wear an app's own colour ("r,g,b" in data-tints, by shape:
  // on the home page each app's shape is in that app's colour).
  const tints = {};
  try { Object.entries(JSON.parse(cv.dataset.tints || '{}')).forEach(([k, v]) => { tints[k] = String(v).split(',').map(Number); }); } catch (e) { /* the page's colour */ }
  const tintOf = (name) => tints[name] || tint;
  const TINTS = 6, STEPS = 12;
  let table = [], tableKey = '';
  function paint(rgb) {                   // the table for one accent colour
    if (rgb.join() === tableKey) return;
    tableKey = rgb.join(); table = [];
    for (let c = 0; c < TINTS; c++) {
      const k = c / (TINTS - 1);
      const r = Math.round(226 + (rgb[0] - 226) * k), g = Math.round(233 + (rgb[1] - 233) * k), b = Math.round(255 + (rgb[2] - 255) * k);
      table.push(Array.from({ length: STEPS + 1 }, (_, a) => `rgba(${r},${g},${b},${(a / STEPS).toFixed(3)})`));
    }
  }
  paint(tint);

  let w = 0, h = 0, cx = 0, cy = 0, R = 0;
  function resize() {
    w = cv.clientWidth; h = cv.clientHeight;
    // Sharp on good screens, but never more pixels than a modest computer can paint smoothly.
    const dpr = Math.max(1, Math.min(window.devicePixelRatio || 1, 2, Math.sqrt(2.2e6 / Math.max(1, w * h))));
    cv.width = Math.round(w * dpr); cv.height = Math.round(h * dpr);
    // Scale each side to the rounded size, so that clearing w x h wipes every
    // pixel: one scale for both left the last row unwiped on some screens, and
    // the points that crossed it piled up into a broken line along the bottom.
    ctx.setTransform(cv.width / Math.max(1, w), 0, 0, cv.height / Math.max(1, h), 0, 0);
    cx = w * 0.5; cy = h * 0.5;
    R = Math.min(w, h) * 0.3;
  }

  let from = nebula, to = shapes[0], idx = 0, phase = 'morph', clock = 0, t = 0;
  const entered = { nebula: 0 }; entered[to.name] = 0;   // when each shape last began to form
  let mx = 0, my = 0, tx = 0, ty = 0;      // pointer tilt (eased)
  const ease = (x) => x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
  const tmp = [0, 0, 0];

  function turn(p, i, ang) {              // rotate point i of p by [y, z, x]
    const x = p[i * 3], y = p[i * 3 + 1], z = p[i * 3 + 2];
    let c = Math.cos(ang[0]), s = Math.sin(ang[0]);
    const x1 = x * c + z * s, z1 = -x * s + z * c;
    c = Math.cos(ang[1]); s = Math.sin(ang[1]);
    const x2 = x1 * c - y * s, y2 = x1 * s + y * c;
    c = Math.cos(ang[2]); s = Math.sin(ang[2]);
    tmp[0] = x2; tmp[1] = y2 * c - z1 * s; tmp[2] = y2 * s + z1 * c;
  }

  // A caption is [number, text, its language, app name]. The app's name,
  // when given, comes first in English, so that its capital letters follow
  // English rules on every page (an Azerbaijani capital i has a dot: "DOMİNO").
  function setCaption(name) {
    if (!cap || !captions[name]) return;
    const [no, words, lang, app] = captions[name];
    cap.classList.remove('on');
    setTimeout(() => {
      const num = document.createElement('b'), text = document.createElement('span'), parts = [num, ' '];
      num.textContent = no;
      if (tints[name]) num.style.color = `rgb(${tints[name].join()})`;
      if (app) {
        const own = document.createElement('span');
        own.lang = 'en'; own.textContent = app;
        parts.push(own, ' · ');
      }
      text.textContent = words;
      if (lang) text.lang = lang;
      cap.replaceChildren(...parts, text);
      cap.classList.add('on');
    }, 350);
  }

  function frame(dt) {
    t += dt; clock += dt;
    // The time a frame runs past the end of a phase counts toward the next,
    // so that each picture takes its time exactly, not a frame more.
    if (phase === 'morph' && clock >= MORPH) {
      phase = 'hold'; clock -= MORPH; from = to;
    } else if (phase === 'hold' && shapes.length > 1 && clock >= holdOf(to.name)) {
      phase = 'morph'; clock -= holdOf(to.name); idx = (idx + 1) % shapes.length; to = shapes[idx]; entered[to.name] = t;
      setCaption(to.name);
    }
    const P = phase === 'morph' ? clock / MORPH : 1;
    mx += (tx - mx) * 0.05; my += (ty - my) * 0.05;
    const aTo = spin[to.name](t, t - entered[to.name]), aFrom = spin[from.name](t, t - entered[from.name]);
    aTo[0] += mx * 0.5; aTo[2] += my * 0.3; aFrom[0] += mx * 0.5; aFrom[2] += my * 0.3;
    const A0 = from.data, B0 = to.data, D = 3.6;
    const pulse = 0.75 + 0.25 * Math.sin(t * 2.4);
    const ta = tintOf(from.name), tb = tintOf(to.name), kt = P < 1 ? ease(P) : 1;
    paint(ta.map((v, n) => Math.round(v + (tb[n] - v) * kt)));

    ctx.clearRect(0, 0, w, h);
    // A soft "atmosphere" behind the Earth, so the oceans read as a sphere.
    const g = to.name === 'globe' ? (P < 1 ? ease(P) : 1) : (from.name === 'globe' && P < 1 ? 1 - ease(P) : 0);
    if (g > 0.01) {
      const rr = R * 1.02;
      const grad = ctx.createRadialGradient(cx - rr * 0.3, cy - rr * 0.35, rr * 0.1, cx, cy, rr);
      grad.addColorStop(0, `rgba(70,110,220,${0.2 * g})`);
      grad.addColorStop(0.7, `rgba(30,50,130,${0.14 * g})`);
      grad.addColorStop(1, `rgba(44,196,184,${0.05 * g})`);
      ctx.globalCompositeOperation = 'source-over';
      ctx.fillStyle = grad; ctx.beginPath(); ctx.arc(cx, cy, rr, 0, 6.283); ctx.fill();
      ctx.strokeStyle = `rgba(127,240,228,${0.3 * g})`; ctx.lineWidth = 1; ctx.stroke();
    }
    ctx.globalCompositeOperation = 'lighter';
    for (let i = 0; i < N; i++) {
      let x, y, z, c, a, s;
      if (P < 1) {
        const k = ease(Math.min(1, Math.max(0, (P - delay[i]) / 0.62)));
        turn(A0.p, i, aFrom); const ax = tmp[0], ay = tmp[1], az = tmp[2];
        turn(B0.p, i, aTo);
        const arc = Math.sin(Math.PI * k) * 0.55;
        x = ax + (tmp[0] - ax) * k + swing[i * 3] * arc;
        y = ay + (tmp[1] - ay) * k + swing[i * 3 + 1] * arc;
        z = az + (tmp[2] - az) * k + swing[i * 3 + 2] * arc;
        c = A0.c[i] + (B0.c[i] - A0.c[i]) * k;
        a = A0.a[i] + (B0.a[i] - A0.a[i]) * k;
        s = A0.s[i] + (B0.s[i] - A0.s[i]) * k;
      } else {
        turn(B0.p, i, aTo); x = tmp[0]; y = tmp[1]; z = tmp[2];
        c = B0.c[i]; a = B0.a[i]; s = B0.s[i];
      }
      const f = Math.min(1, Math.max(0, (z + 1.25) / 2.5));   // 0 far .. 1 near
      const k2 = D / (D - z);
      const px = cx + x * R * k2, py = cy - y * R * k2;
      if (px < -4 || px > w + 4 || py < -4 || py > h + 4) continue;
      let alpha = a * (0.16 + 0.84 * Math.pow(f, 1.6));
      if (s > 1.5) alpha *= pulse;
      const size = (1.05 + 1.75 * f) * s * (small ? 0.85 : 1);
      ctx.fillStyle = table[Math.round(c * (TINTS - 1))][Math.round(Math.min(1, alpha) * STEPS)];
      if (size > 2.6) { ctx.beginPath(); ctx.arc(px, py, size * 0.6, 0, 6.283); ctx.fill(); }
      else ctx.fillRect(px - size / 2, py - size / 2, size, size);
    }
  }

  let visible = true, last = 0;
  function loop(now) {
    const dt = Math.min(0.05, (now - last) / 1000 || 0.016); last = now;
    if (visible && !document.hidden) frame(dt);
    requestAnimationFrame(loop);
  }

  function drawStill() {                  // one calm picture, no movement
    from = to = shapes[0]; entered[to.name] = 0; phase = 'hold'; clock = 0; t = 0.8; frame(0);
  }

  window.addEventListener('resize', () => { resize(); if (still) drawStill(); });
  window.addEventListener('pointermove', (e) => {
    tx = (e.clientX / window.innerWidth - 0.5) * 2;
    ty = (e.clientY / window.innerHeight - 0.5) * 2;
  }, { passive: true });
  if ('IntersectionObserver' in window) {
    new IntersectionObserver((e) => { visible = e[0].isIntersecting; }).observe(cv);
  }

  resize();
  setCaption(to.name);
  if (still) drawStill(); else requestAnimationFrame(loop);
})();
