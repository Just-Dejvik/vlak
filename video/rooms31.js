// Díl 31: čtyři návrhy společenského vagónu (herna, bazén, kino, zimní zahrada) – vkládá se do interiéru vagónu.
// Souřadnice interiéru: podlaha y=1.305, zadní stěna z=-1.375, šířka z ∈ (-1.4, 1.4), délka x ∈ (-5.95, 5.95).
(() => {
  const G = window.__G, I = G.interior;
  const F = 1.305;
  const M = (c, o = {}) => new THREE.MeshStandardMaterial(Object.assign({ color: c, roughness: .7, metalness: 0, flatShading: true }, o));
  const B = (c, o = {}) => new THREE.MeshBasicMaterial(Object.assign({ color: c }, o));
  const box = (w, h, d) => new THREE.BoxGeometry(w, h, d), cyl = (a, b, h, s = 16) => new THREE.CylinderGeometry(a, b, h, s), sph = (r) => new THREE.SphereGeometry(r, 14, 10);
  const mesh = (g, m, x = 0, y = 0, z = 0) => { const o = new THREE.Mesh(g, m); o.position.set(x, y, z); o.castShadow = true; o.receiveShadow = true; return o };
  const tex = (w, h, draw) => { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); const t = new THREE.CanvasTexture(c); t.anisotropy = 8; return t };
  const sign = (txt, col, glow, w = 2.6) => { const t = tex(512, 128, (g, W, H) => { g.fillStyle = 'rgba(0,0,0,0)'; g.clearRect(0, 0, W, H); g.font = "900 92px 'Big Shoulders Display','Arial Black',sans-serif"; g.textAlign = 'center'; g.textBaseline = 'middle'; g.shadowColor = glow; g.shadowBlur = 26; g.fillStyle = col; g.fillText(txt, W / 2, H / 2 + 4); g.fillText(txt, W / 2, H / 2 + 4) });
    return mesh(new THREE.PlaneGeometry(w, w / 4), new THREE.MeshBasicMaterial({ map: t, transparent: true, depthWrite: false })) };
  const defaults = I.children.slice();
  const wall = defaults[1], floor = defaults[3];
  const wall0 = wall.material, floor0 = floor.material;
  const R = {};

  /* 1) HERNA: kulečník, fotbálek, šipky, automat */
  R.herna = () => {
    const g = new THREE.Group();
    wall.material = M(0x23324a, { flatShading: false }); floor.material = M(0x3a2a4a, { flatShading: false });
    const wood = M(0x5a3420), felt = M(0x1f7a4a, { flatShading: false });
    // kulečník
    const pt = new THREE.Group(); pt.position.set(-1.9, 0, .05);
    pt.add(mesh(box(3.0, .16, 1.6), wood, 0, F + .95, 0)); pt.add(mesh(box(2.7, .05, 1.3), felt, 0, F + 1.05, 0));
    for (const [x, z] of [[-1.3, -.6], [1.3, -.6], [-1.3, .6], [1.3, .6]]) pt.add(mesh(box(.18, .9, .18), wood, x, F + .45, z));
    const cols = [0xf2f2f2, 0xf2c230, 0x2a5ad9, 0xd9342b, 0x7a3bb5, 0xf07a1f, 0x2f9a4a, 0x8a1f1f, 0x111111];
    cols.forEach((c, i) => { const r = i ? Math.floor((i - 1) / 3) : 0; pt.add(mesh(sph(.075), M(c, { flatShading: false, roughness: .25 }), i ? .55 + r * .14 : -.75, F + 1.15, i ? ((i - 1) % 3 - 1) * .16 + r * .02 : 0)) });
    const cue = mesh(cyl(.025, .04, 2.4, 8), M(0xd8b07a), -1.9, F + 1.25, .2); cue.rotation.z = Math.PI / 2 - .12; cue.rotation.y = .25; pt.add(cue);
    pt.add(mesh(box(.7, .08, .5), B(0xfff1b0), 0, F + 2.55, 0)); pt.add(mesh(cyl(.02, .02, .9, 6), M(0x222222), 0, F + 3.05, 0));
    g.add(pt);
    // fotbálek
    const fb = new THREE.Group(); fb.position.set(2.0, 0, .15);
    fb.add(mesh(box(1.9, .32, 1.0), M(0x2a3f7a), 0, F + 1.0, 0)); fb.add(mesh(box(1.75, .02, .85), M(0x2f9a4a), 0, F + 1.0, 0));
    for (const [x, z] of [[-.8, -.4], [.8, -.4], [-.8, .4], [.8, .4]]) fb.add(mesh(box(.12, .85, .12), M(0x1e2a4a), x, F + .42, z));
    for (let k = 0; k < 6; k++) { const x = -.75 + k * .3; const rod = mesh(cyl(.02, .02, 1.6, 6), M(0xc0c6cc, { metalness: .8, roughness: .3 }), x, F + 1.12, 0); rod.rotation.x = Math.PI / 2; fb.add(rod);
      for (let p = 0; p < 3; p++) fb.add(mesh(box(.07, .2, .07), M(k % 2 ? 0xd9342b : 0xf2f2f2), x, F + 1.06, -.25 + p * .25)) }
    fb.add(mesh(sph(.05), M(0xffffff), .1, F + 1.04, .1));
    g.add(fb);
    // šipky
    const dt = tex(256, 256, (c, W, H) => { const cx = W / 2; const rings = [[120, '#111'], [104, '#e8dcc0'], [92, '#d9342b'], [80, '#111'], [62, '#e8dcc0'], [48, '#2f9a4a'], [36, '#111'], [18, '#2f9a4a'], [8, '#d9342b']];
      rings.forEach(([r, col]) => { c.fillStyle = col; c.beginPath(); c.arc(cx, cx, r, 0, 7); c.fill() }); c.strokeStyle = '#c9a35a'; c.lineWidth = 2; for (let i = 0; i < 20; i++) { const a = i / 20 * Math.PI * 2; c.beginPath(); c.moveTo(cx, cx); c.lineTo(cx + Math.cos(a) * 104, cx + Math.sin(a) * 104); c.stroke() } });
    g.add(mesh(new THREE.CircleGeometry(.5, 32), new THREE.MeshBasicMaterial({ map: dt }), 4.6, F + 1.6, -1.35));
    for (const [x, y] of [[4.65, F + 1.65], [4.5, F + 1.5], [4.72, F + 1.48]]) { const d = mesh(cyl(.015, .015, .3, 6), M(0xd9342b), x, y, -1.2); d.rotation.x = Math.PI / 2; g.add(d) }
    // automat
    const ar = new THREE.Group(); ar.position.set(-5.2, 0, -.7);
    ar.add(mesh(box(.9, 2.2, .8), M(0x7a2ad9), 0, F + 1.1, 0));
    ar.add(mesh(new THREE.PlaneGeometry(.7, .55), B(0x36f2ff), 0, F + 1.55, .41));
    ar.add(mesh(box(.9, .12, .45), M(0x1a1a2a), 0, F + 1.0, .5)); ar.add(mesh(sph(.06), M(0xd9342b), -.2, F + 1.1, .55)); ar.add(mesh(sph(.05), M(0xf2c230), .15, F + 1.08, .6));
    g.add(ar);
    const s = sign('HERNA', '#ff5ae0', '#ff2bd6', 3.0); s.position.set(.6, F + 2.25, -1.33); g.add(s);
    return g;
  };

  /* 2) BAZÉN: bazén přes celý vagón, tobogán, lehátka */
  R.bazen = () => {
    const g = new THREE.Group();
    const tiles = tex(256, 256, (c, W, H) => { c.fillStyle = '#e9f3f7'; c.fillRect(0, 0, W, H); c.strokeStyle = '#b9d3df'; c.lineWidth = 3; for (let i = 0; i <= 8; i++) { c.beginPath(); c.moveTo(i * 32, 0); c.lineTo(i * 32, H); c.stroke(); c.beginPath(); c.moveTo(0, i * 32); c.lineTo(W, i * 32); c.stroke() } });
    tiles.wrapS = tiles.wrapT = THREE.RepeatWrapping; tiles.repeat.set(6, 2);
    wall.material = new THREE.MeshStandardMaterial({ map: tiles, roughness: .4 }); floor.material = M(0xe9f3f7, { flatShading: false });
    const water = tex(512, 256, (c, W, H) => { const gr = c.createLinearGradient(0, 0, W, H); gr.addColorStop(0, '#41c8ea'); gr.addColorStop(1, '#1b8fc6'); c.fillStyle = gr; c.fillRect(0, 0, W, H);
      c.strokeStyle = 'rgba(255,255,255,.5)'; c.lineWidth = 3; for (let i = 0; i < 16; i++) { const y = 8 + i * 16; c.beginPath(); for (let x = 0; x <= W; x += 8) c.lineTo(x, y + Math.sin(x / 20 + i * 1.7) * 4); c.stroke() } });
    water.wrapS = water.wrapT = THREE.RepeatWrapping;
    // okraj a voda
    const rim = M(0xffffff, { flatShading: false });
    g.add(mesh(box(8.6, .3, .2), rim, -.9, F + .15, -1.15)); g.add(mesh(box(8.6, .3, .2), rim, -.9, F + .15, 1.15)); g.add(mesh(box(.2, .3, 2.5), rim, -5.2, F + .15, 0)); g.add(mesh(box(.2, .3, 2.5), rim, 3.4, F + .15, 0));
    const wm = new THREE.MeshStandardMaterial({ map: water, roughness: .15, metalness: .1, transparent: true, opacity: .92 });
    const wp = mesh(new THREE.PlaneGeometry(8.4, 2.1), wm, -.9, F + .22, 0); wp.rotation.x = -Math.PI / 2; g.add(wp); window.__water = water;
    // tobogán
    const sl = new THREE.Group(); sl.position.set(-4.6, 0, -.6);
    const slm = M(0xf2c230, { flatShading: false });
    for (let i = 0; i < 9; i++) { const u = i / 8; const seg = mesh(box(.55, .08, .62), slm, .35 + u * 2.6, F + 2.55 - u * 2.1, Math.sin(u * 3) * .25); seg.rotation.z = -.62; g.add(seg); seg.position.add(sl.position) }
    g.add(mesh(box(.6, .08, .6), slm, -4.4, F + 2.7, -.6));
    for (const z of [-.85, -.35]) g.add(mesh(box(.06, 2.7, .06), M(0xd9d9d9, { metalness: .6 }), -4.7, F + 1.35, z));
    for (let k = 0; k < 6; k++) g.add(mesh(box(.06, .05, .5), M(0xd9d9d9), -4.7, F + .4 + k * .4, -.6));
    // lehátka, slunečník, kruh, palma
    for (const x of [4.3, 5.35]) { const l = new THREE.Group(); l.position.set(x, 0, .2); l.add(mesh(box(.75, .1, 1.7), M(0xffffff), 0, F + .45, 0)); const back = mesh(box(.75, .1, .7), M(0xffffff), 0, F + .7, -.85); back.rotation.x = -.7; l.add(back);
      l.add(mesh(box(.7, .04, 1.6), M(x > 5 ? 0xf07a1f : 0x2a8fd9), 0, F + .52, .05)); for (const z of [-.7, .7]) l.add(mesh(box(.7, .4, .06), M(0xcccccc), 0, F + .2, z)); g.add(l) }
    g.add(mesh(cyl(.03, .03, 2.4, 6), M(0xdddddd), 4.85, F + 1.2, -.9));
    const um = new THREE.Mesh(new THREE.ConeGeometry(1.1, .45, 8, 1, true), new THREE.MeshStandardMaterial({ color: 0xd9342b, side: THREE.DoubleSide, flatShading: true })); um.position.set(4.85, F + 2.45, -.9); g.add(um);
    const ring = mesh(new THREE.TorusGeometry(.32, .11, 10, 20), M(0xff5a5a, { flatShading: false }), -1.5, F + .3, .2); ring.rotation.x = Math.PI / 2; g.add(ring); window.__ring = ring;
    const ball = mesh(sph(.22), M(0xffffff, { flatShading: false }), 1.4, F + .38, -.3); g.add(ball);
    return g;
  };

  /* 3) KINO: plátno, sedačky, popcorn */
  R.kino = () => {
    const g = new THREE.Group();
    wall.material = M(0x141018, { flatShading: false }); floor.material = M(0x3a1018, { flatShading: false });
    const film = tex(512, 256, (c, W, H) => { const gr = c.createLinearGradient(0, 0, 0, H); gr.addColorStop(0, '#2f6fb8'); gr.addColorStop(.6, '#9fd0f2'); gr.addColorStop(.6, '#5e9e4a'); gr.addColorStop(1, '#3f7a3a'); c.fillStyle = gr; c.fillRect(0, 0, W, H);
      c.fillStyle = '#ffe27a'; c.beginPath(); c.arc(400, 60, 28, 0, 7); c.fill(); c.fillStyle = '#2f6b4a'; c.fillRect(120, 120, 150, 50); c.fillStyle = '#1e2a24'; c.fillRect(250, 100, 18, 30); c.fillStyle = '#b5302a'; c.fillRect(270, 128, 110, 42);
      c.fillStyle = '#222'; for (const x of [140, 190, 240, 290, 340]) { c.beginPath(); c.arc(x, 176, 12, 0, 7); c.fill() } c.fillStyle = 'rgba(255,255,255,.85)'; for (let i = 0; i < 5; i++) { c.beginPath(); c.arc(255 - i * 16, 90 - i * 12, 10 + i * 3, 0, 7); c.fill() } });
    g.add(mesh(box(6.4, 3.0, .08), M(0x0a0a0a), 0, F + 1.6, -1.32));
    const scr = mesh(new THREE.PlaneGeometry(6.0, 2.7), new THREE.MeshBasicMaterial({ map: film }), 0, F + 1.6, -1.27); g.add(scr); window.__film = film;
    for (const x of [-3.45, 3.45]) g.add(mesh(box(.5, 3.0, .3), M(0x8a1f2a, { flatShading: false }), x, F + 1.5, -1.15));
    const seat = M(0xb5302a, { flatShading: false });
    for (let k = 0; k < 7; k++) { const x = -4.5 + k * 1.5; const st = new THREE.Group(); st.position.set(x, 0, .75); st.scale.setScalar(.8); st.add(mesh(box(1.05, .22, .7), seat, 0, F + .45, 0)); st.add(mesh(box(1.05, .75, .16), seat, 0, F + .8, .35)); for (const xx of [-.56, .56]) st.add(mesh(box(.08, .4, .7), M(0x2a0d14), xx, F + .45, 0)); g.add(st) }
    // popcorn
    const pc = new THREE.Group(); pc.position.set(-5.3, 0, -.6);
    pc.add(mesh(box(.9, 1.3, .7), M(0xd9342b), 0, F + .65, 0)); pc.add(mesh(box(.85, .7, .65), M(0xfff6d6, { transparent: true, opacity: .6 }), 0, F + 1.65, 0));
    for (let i = 0; i < 26; i++) pc.add(mesh(sph(.06), M(0xfff1b0), (Math.sin(i * 7) * .35), F + 1.38 + (i % 4) * .05, Math.cos(i * 3) * .25));
    g.add(pc);
    const s = sign('KINO', '#ffd23f', '#ffae00', 2.2); s.position.set(4.6, F + 2.6, -1.3); g.add(s);
    return g;
  };

  /* 4) ZIMNÍ ZAHRADA: stromy, lavičky, fontána, květiny */
  R.zahrada = () => {
    const g = new THREE.Group();
    const leaves = tex(512, 128, (c, W, H) => { c.fillStyle = '#cfe8f2'; c.fillRect(0, 0, W, H); c.strokeStyle = '#ffffff'; c.lineWidth = 4; for (let i = 0; i <= 8; i++) { c.beginPath(); c.moveTo(i * 64, 0); c.lineTo(i * 64, H); c.stroke() } c.beginPath(); c.moveTo(0, 64); c.lineTo(W, 64); c.stroke();
      for (let i = 0; i < 40; i++) { c.fillStyle = `rgba(80,${140 + i % 60},90,.55)`; c.beginPath(); c.ellipse(Math.random() * W, 90 + Math.random() * 38, 18, 8, Math.random() * 3, 0, 7); c.fill() } });
    wall.material = new THREE.MeshStandardMaterial({ map: leaves, roughness: .3 }); floor.material = M(0x5fa04a, { flatShading: false });
    // cestička
    const path = mesh(new THREE.PlaneGeometry(10.5, .9), M(0xd8c39a, { flatShading: false }), 0, F + .01, .55); path.rotation.x = -Math.PI / 2; g.add(path);
    // fontána
    const fo = new THREE.Group(); fo.position.set(0, 0, -.25);
    fo.add(mesh(cyl(.95, 1.05, .35, 24), M(0xd9d9d9), 0, F + .18, 0)); const wtr = mesh(cyl(.85, .85, .04, 24), M(0x41c8ea, { flatShading: false, roughness: .1 }), 0, F + .33, 0); fo.add(wtr);
    fo.add(mesh(cyl(.12, .18, .9, 12), M(0xd9d9d9), 0, F + .75, 0)); fo.add(mesh(cyl(.45, .3, .14, 18), M(0xd9d9d9), 0, F + 1.2, 0));
    const jets = []; for (let i = 0; i < 16; i++) { const d = mesh(sph(.05), new THREE.MeshBasicMaterial({ color: 0xbfeaff, transparent: true, opacity: .85 }), 0, F + 1.3, 0); fo.add(d); jets.push(d) } window.__jets = jets;
    g.add(fo);
    // stromy v květináčích
    for (const [x, z, s] of [[-4.9, -.8, 1.1], [-2.6, -.95, .9], [2.6, -.95, .95], [4.9, -.8, 1.15]]) { const t = new THREE.Group(); t.position.set(x, 0, z); t.scale.setScalar(s);
      t.add(mesh(cyl(.35, .28, .5, 12), M(0xb0603a), 0, F + .25, 0)); t.add(mesh(cyl(.07, .09, 1.1, 8), M(0x6a4428), 0, F + 1.0, 0));
      for (let k = 0; k < 4; k++) t.add(mesh(new THREE.IcosahedronGeometry(.55 - k * .08, 0), M([0x3f8a4a, 0x4fa35a, 0x2f7a3f][k % 3]), Math.sin(k * 2) * .2, F + 1.65 + k * .32, Math.cos(k * 2) * .15)); g.add(t) }
    // lavičky
    for (const x of [-1.9, 1.9]) { const b = new THREE.Group(); b.position.set(x, 0, .25);
      for (let k = 0; k < 4; k++) b.add(mesh(box(1.5, .06, .12), M(0x8a5a2b), 0, F + .55, -.18 + k * .13)); for (let k = 0; k < 3; k++) { const r = mesh(box(1.5, .06, .1), M(0x8a5a2b), 0, F + .75 + k * .14, -.3); b.add(r) }
      for (const xx of [-.65, .65]) b.add(mesh(box(.08, .55, .5), M(0x333333), xx, F + .3, 0)); g.add(b) }
    // květiny
    const fc = [0xff5a7a, 0xffd23f, 0xb06aff, 0xffffff, 0xff8a3a];
    for (let i = 0; i < 60; i++) { const x = -5.6 + (i * 0.19) % 11.2, z = (i % 2 ? -1.2 : 1.15) + Math.sin(i) * .08; g.add(mesh(cyl(.01, .01, .3, 4), M(0x2f7a3f), x, F + .15, z)); g.add(mesh(sph(.07), M(fc[i % 5]), x, F + .32, z)) }
    // žárovky
    for (let k = 0; k < 14; k++) g.add(mesh(sph(.06), new THREE.MeshBasicMaterial({ color: 0xfff0b0 }), -5.5 + k * .85, F + 2.6 - Math.sin(k * .45) * .15, -1.2));
    return g;
  };

  let cur = null;
  window.setRoom = (name) => {
    if (cur) { I.remove(cur); cur = null }
    defaults.forEach(o => { o.visible = (o === wall || o === floor) });
    if (!name) { defaults.forEach(o => o.visible = true); wall.material = wall0; floor.material = floor0; return }
    cur = R[name](); I.add(cur);
  };
  // animace: voda, fontána, film
  window.roomTick = (t) => {
    if (window.__water) { window.__water.offset.x = t * .05; window.__water.offset.y = Math.sin(t) * .02 }
    if (window.__ring) window.__ring.position.y = 1.305 + .3 + Math.sin(t * 2) * .03;
    if (window.__jets) window.__jets.forEach((d, i) => { const k = ((t * .9 + i / 16) % 1); const a = i / 16 * Math.PI * 2; d.position.set(Math.cos(a) * k * .7, 1.305 + 1.3 + k * .6 - k * k * 1.2, Math.sin(a) * k * .7) });
  };
})();

// kamera do interiéru: trochu shora, pomalý posun
window.roomCam = (x0, u) => { window.__camOv = (cam) => { const X = window.__G.interior.position.x; cam.position.set(X + x0 + u() * 1.2, 4.2, 11.5); cam.lookAt(X + x0 * .6 + u() * 1.2, 2.3, -.6) } };
