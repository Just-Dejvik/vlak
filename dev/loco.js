  /* ---------- LOCOMOTIVE (10K upgrade) ----------
     Varianty: A = Královský expres, B = Art-deco streamliner, C = Gigant. Výběr ?loco=A|B|C (jen pro náhledy návrhu). */
  const LOCO_V=(()=>{const q=(new URLSearchParams(location.search).get("loco")||"").toUpperCase();return "ABC".includes(q)&&q?q:LOCO_DEFAULT})();
  const loco=new THREE.Group();scene.add(loco);
  const LOCO={rods:[],wheels:[],chim:{x:13.45,y:6},steamX:14.6,cr:.5};
  const locoWheels=LOCO.wheels;
  const copperMat=paint(0xc8703a,{roughness:.22,metalness:.95,envMapIntensity:1.3});
  const steelMat=paint(0xc3c9d0,{roughness:.16,metalness:1,envMapIntensity:1.25});
  const chromeMat=paint(0xe9edf2,{roughness:.08,metalness:1,envMapIntensity:1.6});
  const glassMat=new THREE.MeshStandardMaterial({color:0x1b2a36,roughness:.05,metalness:.6,envMap:trainEnv,envMapIntensity:1.4,transparent:true,opacity:.75});
  const lampLens=new THREE.MeshBasicMaterial({color:0xfff6d8});
  const PAL={A:{body:0x163c7a,dark:0x101a2e,trim:0xa8162a,spoke:"#b3202a",rim:"#151820",hub:"#e2b356",line:"rgba(236,196,104,"},
             B:{body:0x9c1426,dark:0x17181c,trim:0x17181c,spoke:"#17181c",rim:"#17181c",hub:"#d9dde2",line:"rgba(236,240,245,"},
             C:{body:0x17191d,dark:0x0f1013,trim:0xb3202a,spoke:"#b3202a",rim:"#eceff2",hub:"#e2b356",line:"rgba(236,196,104,"}}[LOCO_V];
  const bodyMat=paint(PAL.body,{roughness:.2,metalness:.38,envMapIntensity:1.15});
  const darkMat=paint(PAL.dark,{roughness:.38,metalness:.5});
  const trimMat=paint(PAL.trim,{roughness:.3,metalness:.25});
  const red=trimMat;
  const graphite=paint(0x5d636b,{roughness:.32,metalness:.75,envMapIntensity:1.1});
  const driveFace=paint(0xffffff,{map:wheelFace(LOCO_V==="C"?12:16,PAL.spoke,PAL.rim,PAL.hub,true),roughness:.3,metalness:.35});
  const smallFace=paint(0xffffff,{map:wheelFace(10,PAL.spoke,PAL.rim,PAL.hub),roughness:.3,metalness:.35});
  const H=(o,rx=0,ry=0,rz=0)=>{o.rotation.set(rx,ry,rz);loco.add(o);return o};
  const X=Math.PI/2;
  const lineTex=(w,h,r=16,col=PAL.line)=>new THREE.MeshBasicMaterial({transparent:true,depthWrite:false,map:canvasTex(w,h,(g,W,Hh)=>{for(const [ins,lw,a] of [[12,6,.95],[24,2.5,.7]]){g.strokeStyle=col+a+")";g.lineWidth=lw;g.beginPath();g.roundRect(ins,ins,W-2*ins,Hh-2*ins,r);g.stroke()}
    g.fillStyle=col+".95)";for(const [x,y] of [[24,24],[W-24,24],[24,Hh-24],[W-24,Hh-24]]){g.beginPath();g.arc(x,y,5,0,7);g.fill()}})});
  const textPlane=(w,h,draw,px=512)=>new THREE.MeshBasicMaterial({transparent:true,depthWrite:false,map:canvasTex(px,Math.round(px*h/w),draw)});
  const crest=(g,W,Hh,fg="#f2d68a",bg="#0f1a30")=>{const c=W/2,R=Math.min(W,Hh)/2-6;g.fillStyle="#c9973f";g.beginPath();g.arc(c,Hh/2,R,0,7);g.fill();g.fillStyle=bg;g.beginPath();g.arc(c,Hh/2,R-9,0,7);g.fill();
    g.strokeStyle="#c9973f";g.lineWidth=3;g.beginPath();g.arc(c,Hh/2,R-18,0,7);g.stroke();g.fillStyle=fg;g.textAlign="center";g.textBaseline="middle";g.font=`900 ${Math.round(R*.95)}px 'Big Shoulders Display','Arial Black',sans-serif`;g.fillText("10K",c,Hh/2+R*.05);
    g.font=`700 ${Math.round(R*.2)}px 'IBM Plex Mono',monospace`;g.fillText("VLAK FOLLOWERŮ",c,Hh/2+R*.62);g.fillText("★ ★ ★",c,Hh/2-R*.58)};

  // ---- kola + rozvod (společné) ----
  function wheelSet(list){for(const [wx,r,drive] of list)for(const z of [1.3,-1.3]){const wg=new THREE.Group();wg.position.set(wx,r+.05,z);const fm=drive?driveFace:smallFace;
      const w=new THREE.Mesh(cyl(r,r,.26,36),[steelMat,fm,fm]);w.rotation.x=X;wg.add(w);const fl=mesh(cyl(r+.06,r+.06,.06,36),darkMat,0,0,z>0?-.12:.12);fl.rotation.x=X;wg.add(fl);
      if(drive){const pin=mesh(cyl(.1,.1,.34,12),steelMat,LOCO.cr,0,z>0?.22:-.22);pin.rotation.x=X;wg.add(pin)}loco.add(wg);LOCO.wheels.push({m:wg,r})}}
  function gear(cfg){Object.assign(LOCO,cfg);const {cy,cyl0,cyl1,cylR,cplLen}=cfg;
    for(const [z,ph] of [[1,0],[-1,X]]){const zs=z*1.56;
      const c=H(mesh(cyl(cylR,cylR,cyl1-cyl0,28),cfg.cylMat||bodyMat,(cyl0+cyl1)/2,cy,z*1.62),0,0,X);for(const x of [cyl0,cyl1])H(mesh(cyl(cylR+.04,cylR+.04,.08,28),chromeMat,x,cy,z*1.62),0,0,X);
      for(const dy of [-.2,.2])H(mesh(box(2.6,.06,.08),steelMat,cyl0-1.3,cy+dy,zs+.04*z));
      const cpl=mesh(box(cplLen,.17,.09),steelMat,0,0,z*1.5);loco.add(cpl);const main=mesh(box(cfg.ml,.2,.09),steelMat,0,0,z*1.6);loco.add(main);
      const cross=mesh(box(.5,.34,.2),chromeMat,0,cy,zs+.06*z);loco.add(cross);const prod=mesh(cyl(.055,.055,1.6,10),chromeMat,0,cy,zs+.06*z);prod.rotation.z=X;loco.add(prod);
      LOCO.rods.push({z,ph,cpl,main,cross,prod})}}
  // ---- kabina (dutá, okno vpředu na straně kamery) + strojvedoucí ----
  function cab(mat,roofMat){for(const [w,h,d,x,y,zz] of [[3.6,3.4,.12,3.6,2.9,-1.44],[.12,3.4,3,1.86,2.9,0],[.12,3.4,3,5.34,2.9,0],[3.6,1.75,.12,3.6,2.075,1.44],[3.6,.55,.12,3.6,4.325,1.44],[1.05,1.1,.12,2.325,3.5,1.44],[1.05,1.1,.12,4.875,3.5,1.44]])H(mesh(box(w,h,d),mat,x,y,zz));
    H(mesh(archGeo(4.7,1.9,.48,.14),roofMat,3.6,4.62,0));H(mesh(box(3.9,.1,3.2),roofMat,3.6,4.6,0));
    H(mesh(new THREE.PlaneGeometry(3.36,3.2),new THREE.MeshStandardMaterial({color:0x3a3226,roughness:.9}),3.6,2.9,-1.37));
    for(const [w,h,x,y] of [[1.64,.09,3.6,4.06],[1.64,.09,3.6,2.94],[.09,1.2,2.78,3.5],[.09,1.2,4.42,3.5]])H(mesh(box(w,h,.16),brassMat,x,y,1.47));
    for(const z of [-.9,.9]){H(mesh(new THREE.CircleGeometry(.36,24),glassMat,5.42,3.85,z),0,X,0);H(mesh(new THREE.TorusGeometry(.37,.045,8,24),brassMat,5.43,3.85,z),0,X,0)}
    H(mesh(box(.9,.5,.8),darkMat,3.6,2.1,.25));
    for(const z of [-1.5,1.5])H(mesh(cyl(.035,.035,1.6,8),brassMat,1.8,3.2,z));for(const z of [-1.5,1.5])H(mesh(cyl(.035,.035,1.6,8),brassMat,5.4,3.2,z))}
  const driverSlot=new THREE.Group();driverSlot.position.set(3.6,2.12,.2);driverSlot.scale.setScalar(1.2);loco.add(driverSlot);
  const cabLight=new THREE.PointLight(0xffe4b8,0,5,1.6);cabLight.position.set(3.6,4.1,.9);loco.add(cabLight);
  let driverAv=null,driverKey="";
  // ---- tendr ----
  function tender(mat,label){H(mesh(box(4.6,2.5,2.95),mat,-.65,2.3,0));H(mesh(box(4.7,.16,3.05),darkMat,-.65,3.6,0));H(mesh(box(4.7,.12,3.05),brassMat,-.65,1.08,0));
    for(const z of [-1,1]){H(mesh(new THREE.PlaneGeometry(4.3,2.1),lineTex(560,274),-.65,2.3,z*1.482),0,z>0?0:Math.PI,0);
      H(mesh(new THREE.PlaneGeometry(3.6,.55),textPlane(3.6,.55,(g,W,Hh)=>{g.fillStyle=PAL.line+".98)";g.font="700 46px Georgia,'Times New Roman',serif";g.textAlign="center";g.textBaseline="middle";g.shadowColor="rgba(0,0,0,.45)";g.shadowBlur=6;g.fillText(label,W/2,Hh/2+2)}),-.65,2.55,z*1.49),0,z>0?0:Math.PI,0)}
    const coalM=paint(0x15171b,{roughness:.55,metalness:.12,flatShading:true});const r=rng(77);for(let i=0;i<30;i++){const c=mesh(new THREE.DodecahedronGeometry(.26+r()*.22,0),coalM,-2.6+r()*3.8,3.62+r()*.38,-1.1+r()*2.2);c.rotation.set(r()*3,r()*3,r()*3);loco.add(c)}
    for(const x of [-2.75,1.45])H(mesh(box(.12,.5,3.0),darkMat,x,3.85,0))}
  // ---- přední reflektor + kužel světla ----
  function headlamp(x,y,big){const s=big?1.35:1;const hous=H(mesh(cyl(.36*s,.4*s,.7*s,24),darkMat,x-.2,y,0),0,0,X);H(mesh(new THREE.TorusGeometry(.3*s,.06*s,8,28),chromeMat,x+.16*s,y,0),0,X,0);
    H(mesh(new THREE.CircleGeometry(.28*s,24),lampLens,x+.17*s,y,0),0,X,0);const gl=new THREE.Sprite(new THREE.SpriteMaterial({map:sparkTex,color:0xfff0c8,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,opacity:.55}));gl.scale.setScalar(1.6*s);gl.position.set(x+.3,y,0);loco.add(gl);LOCO.lampGlow=gl;LOCO.lamp={x:x+.2,y};}
  // ---- nárazníky + spřáhlo ----
  function buffers(x,mat){H(mesh(box(.42,.7,3.05),mat,x,1.45,0));for(const z of [-1.08,1.08]){H(mesh(cyl(.1,.1,.42,12),darkMat,x+.38,1.45,z),0,0,X);H(mesh(cyl(.27,.27,.08,22),chromeMat,x+.6,1.45,z),0,0,X)}
    H(mesh(box(.3,.12,.12),steelMat,x+.36,1.45,0));H(mesh(new THREE.TorusGeometry(.1,.035,6,12),steelMat,x+.55,1.45,0))}

  if(LOCO_V==="A"){
    /* ===== A: KRÁLOVSKÝ EXPRES — Pacific 4-6-2, královská modrá se zlatem ===== */
    tender(bodyMat,"VLAK FOLLOWERŮ");cab(bodyMat,darkMat);
    H(mesh(new THREE.PlaneGeometry(3.4,1.55),lineTex(448,204),3.6,2.07,1.505));
    H(mesh(new THREE.PlaneGeometry(1.15,1.15),textPlane(1,1,(g,W,Hh)=>crest(g,W,Hh)),3.6,2.12,1.52));
    H(mesh(box(16.2,.5,2.35),darkMat,7.2,1.3,0));
    // kotel: mírně kónický, zlaté pásy a jemné linky
    H(mesh(cyl(1.38,1.5,8.7,48),bodyMat,9.7,3.15,0),0,0,X);
    for(const bx of [5.5,6.9,8.6,10.3,12.0,13.7]){const rr=1.5-(bx-5.35)/8.7*.12;H(mesh(cyl(rr+.035,rr+.035,.12,48),brassMat,bx,3.15,0),0,0,X)}
    H(mesh(cyl(1.5,1.5,1.7,48),darkMat,14.9,3.15,0),0,0,X);H(mesh(box(1.7,1.0,2.2),darkMat,14.9,2.0,0));
    H(mesh(lathe([[0,0],[1.42,0],[1.42,.1],[1.3,.22],[.9,.34],[0,.38]],40),darkMat,15.75,3.15,0),0,0,-X);H(mesh(new THREE.TorusGeometry(1.43,.06,10,48),chromeMat,15.78,3.15,0),0,X,0);
    for(let i=0;i<20;i++){const a=i/20*Math.PI*2;H(mesh(sph(.045,8,6),chromeMat,15.8,3.15+Math.sin(a)*1.32,Math.cos(a)*1.32))}
    H(mesh(new THREE.CircleGeometry(.5,32),textPlane(1,1,(g,W,Hh)=>crest(g,W,Hh)),16.17,3.25,0),0,X,0);
    H(mesh(new THREE.PlaneGeometry(1.25,.36),textPlane(1.25,.36,(g,W,Hh)=>{g.fillStyle="#c9973f";g.beginPath();g.roundRect(0,0,W,Hh,14);g.fill();g.fillStyle="#0f1a30";g.beginPath();g.roundRect(8,8,W-16,Hh-16,10);g.fill();g.fillStyle="#f2d68a";g.font="700 92px Georgia,serif";g.textAlign="center";g.textBaseline="middle";g.fillText("10 000",W/2,Hh/2+6)}),16.06,2.35,0),0,X,0);
    // komín s měděnou korunou, dóm, ventily, píšťala, pískovník
    H(mesh(lathe([[0,0],[.82,0],[.6,.18],[.5,.45],[.47,1.25],[.55,1.5],[.66,1.68],[.7,1.78],[.62,1.86],[.45,1.86],[.45,1.1],[0,1.1]],32),darkMat,14.75,4.35,0));
    H(mesh(lathe([[.55,0],[.68,.05],[.75,.16],[.68,.26],[.55,.26]],32),copperMat,14.75,6.02,0));
    H(mesh(lathe([[0,0],[1.0,0],[.78,.16],[.7,.52],[.63,.86],[.48,1.06],[.24,1.16],[0,1.18]],32),brassMat,10.6,4.35,0));
    H(mesh(lathe([[0,0],[.8,0],[.62,.14],[.56,.5],[.43,.7],[0,.76]],28),bodyMat,8.2,4.4,0));H(mesh(cyl(.32,.36,.1,22),brassMat,8.2,5.18,0));
    for(const dz of [-.24,.24])H(mesh(lathe([[.17,0],[.13,.1],[.11,.45],[.16,.53],[.13,.6],[0,.64]],16),brassMat,6.4,4.5,dz));
    const whistle=H(mesh(lathe([[.075,0],[.075,.32],[.14,.36],[.14,.68],[.17,.72],[0,.8]],16),brassMat,5.85,4.52,0));LOCO.whistle={x:5.85,y:5.4};
    for(const z of [-1.48,1.48]){H(mesh(cyl(.04,.04,8,8),brassMat,9.9,3.75,z),0,0,X);for(const x of [6.4,8.6,10.8,13.0])H(mesh(cyl(.025,.025,.42,6),brassMat,x,3.55,z*.95))}
    for(const z of [-1,1]){H(mesh(cyl(.07,.07,7.5,10),copperMat,10.2,2.55,z*1.42),0,0,X)}
    // kouřové štíty se znakem
    {const sh=new THREE.Shape();sh.moveTo(0,0);sh.lineTo(2.9,0);sh.lineTo(2.9,1.7);sh.quadraticCurveTo(2.9,2.25,2.35,2.25);sh.lineTo(.2,2.25);sh.lineTo(0,1.9);sh.lineTo(0,0);
     const dg=new THREE.ExtrudeGeometry(sh,{depth:.06,bevelEnabled:true,bevelThickness:.02,bevelSize:.02,bevelSegments:1});
     for(const z of [-1,1]){H(mesh(dg,bodyMat,13.4,2.55,z>0?1.62:-1.68));H(mesh(new THREE.PlaneGeometry(2.6,1.95),lineTex(400,300,26),14.8,3.65,z*1.72),0,z>0?0:Math.PI,0);
       H(mesh(new THREE.CircleGeometry(.52,32),textPlane(1,1,(g,W,Hh)=>crest(g,W,Hh)),14.75,3.7,z*1.735),0,z>0?0:Math.PI,0)}}
    // lávka s červenou bočnicí a zlatou linkou
    for(const z of [-1,1]){H(mesh(box(10.8,.09,.6),darkMat,10.6,2.5,z*1.62));H(mesh(box(10.8,.3,.05),trimMat,10.6,2.32,z*1.93));H(mesh(box(10.8,.035,.055),brassMat,10.6,2.22,z*1.935))}
    wheelSet([[-2.3,.5],[-.8,.5],[.7,.5],[4.55,.62],[7.0,1.15,1],[9.45,1.15,1],[11.9,1.15,1],[14.1,.58],[15.3,.58]]);
    gear({mx:9.45,my:1.2,dr:1.15,cy:1.72,ml:3.4,pl:1.6,cplX:9.45,cplLen:5.0,cyl0:13.4,cyl1:15.0,cylR:.48,cylMat:bodyMat});
    headlamp(15.95,4.75,false);for(const z of [-1.0,1.0]){H(mesh(box(.32,.36,.3),darkMat,15.9,2.0,z));H(mesh(new THREE.CircleGeometry(.11,16),lampLens,16.07,2.0,z),0,X,0)}
    buffers(16.05,trimMat);for(let i=-4;i<=4;i++){const sl=mesh(box(.09,1.15,.13),darkMat,16.45-Math.abs(i)*.05,.7,i*.32);sl.rotation.z=-.75;sl.rotation.y=i*.06;loco.add(sl)}
    LOCO.chim={x:14.75-.4,y:6.2};LOCO.steamX=14.2;
  }
  if(LOCO_V==="B"){
    /* ===== B: ART-DECO STREAMLINER — karmínový „náboj“ s chromovými pruhy ===== */
    cab(bodyMat,darkMat);
    // tendr zakrytý: hladká skříň se zaoblenou střechou a pruhy
    H(mesh(box(4.7,2.6,2.95),bodyMat,-.65,2.35,0));H(mesh(archGeo(4.7,1.47,.4,.1),bodyMat,-.65,3.65,0));
    H(mesh(box(16.6,.55,2.35),darkMat,7.2,1.3,0));
    // skříň kotle: válec + spodní zástěra, nos = protáhlá polokoule s „klínem“
    const cy=3.3,R=1.52;H(mesh(cyl(R,R,8.2,56),bodyMat,9.45,cy,0),0,0,X);
    H(mesh(box(8.2,1.4,3.04),bodyMat,9.45,2.25,0));
    {const n=mesh(new THREE.SphereGeometry(1,48,32,0,Math.PI*2,0,Math.PI/2),bodyMat,13.55,cy,0);n.rotation.z=-X;n.scale.set(R,2.75,R);loco.add(n);
     const lower=mesh(new THREE.CylinderGeometry(1,1,1.4,48,1,false,0,Math.PI),bodyMat,13.55,2.25,0);lower.rotation.y=-X;lower.scale.set(2.75,1,1.52);loco.add(lower);
     const cap=mesh(new THREE.CircleGeometry(1,48,0,Math.PI),bodyMat,13.55,1.55,0);cap.rotation.set(X,0,-X);cap.scale.set(1.52,2.75,1);loco.add(cap)}
    // zástěry nad koly (s výřezem) a černá spodní linka
    for(const z of [-1,1]){H(mesh(box(13.0,.9,.06),bodyMat,9.0,1.95,z*1.52));H(mesh(box(13.0,.14,.07),darkMat,9.0,1.48,z*1.525))}
    // chromové „rychlostní“ pruhy po celé délce + vousy na nose
    for(const [dy,w] of [[0,.075],[.2,.05],[.36,.035]])for(const z of [-1,1]){H(mesh(box(17.4,w,.03),chromeMat,5.2,2.55+dy,z*1.535));}
    for(const [dy,w] of [[0,.075],[.2,.05],[.36,.035]]){const v=mesh(new THREE.TorusGeometry(1.53,w/2,6,40,Math.PI),chromeMat,13.55,2.55+dy,0);v.rotation.set(X,0,-X);v.scale.set(2.73/1.53,1,1);loco.add(v)}
    // nosový znak a vestavěný reflektor
    H(mesh(new THREE.CircleGeometry(.46,32),textPlane(1,1,(g,W,Hh)=>crest(g,W,Hh,"#f2f4f7","#17181c")),16.2,3.3,0),0,X,0);
    headlamp(15.75,4.3,false);
    // plochý komín (štěrbina) a dóm schovaný ve skříni
    H(mesh(box(.9,.12,.5),darkMat,13.5,cy+R+.02,0));const whistle=H(mesh(cyl(.07,.09,.35,12),chromeMat,6.0,cy+R+.12,0));LOCO.whistle={x:6.0,y:cy+R+.5};
    H(mesh(box(3.0,.5,.06),textPlane(3,.5,(g,W,Hh)=>{g.fillStyle="#f2f4f7";g.font="italic 900 64px 'Big Shoulders Display','Arial Black',sans-serif";g.textAlign="center";g.textBaseline="middle";g.fillText("VLAK FOLLOWERŮ",W/2,Hh/2+4)}),-.65,2.0,1.49));
    H(mesh(new THREE.PlaneGeometry(1.0,1.0),textPlane(1,1,(g,W,Hh)=>crest(g,W,Hh,"#f2f4f7","#17181c")),3.6,2.1,1.52));
    wheelSet([[-2.3,.5],[-.8,.5],[.7,.5],[4.55,.62],[7.0,1.15,1],[9.45,1.15,1],[11.9,1.15,1],[14.1,.58],[15.3,.58]]);
    gear({mx:9.45,my:1.2,dr:1.15,cy:1.72,ml:3.4,pl:1.6,cplX:9.45,cplLen:5.0,cyl0:13.4,cyl1:15.0,cylR:.48,cylMat:darkMat});
    buffers(16.05,darkMat);
    LOCO.chim={x:13.5-.4,y:cy+R+.4};LOCO.steamX=14.2;
  }
  if(LOCO_V==="C"){
    /* ===== C: GIGANT — těžká americká mašina, černá + stříbrná dýmnice + velký reflektor ===== */
    tender(bodyMat,"VLAK FOLLOWERŮ");cab(bodyMat,trimMat);
    H(mesh(new THREE.PlaneGeometry(3.4,1.55),lineTex(448,204),3.6,2.07,1.505));H(mesh(new THREE.PlaneGeometry(1.15,1.15),textPlane(1,1,(g,W,Hh)=>crest(g,W,Hh,"#f2d68a","#17191d")),3.6,2.12,1.52));
    H(mesh(box(16.4,.55,2.4),darkMat,7.3,1.25,0));
    const cy=3.35,R=1.62;H(mesh(cyl(R,R,8.6,48),bodyMat,9.65,cy,0),0,0,X);for(const bx of [5.6,7.4,9.6,11.8,13.7])H(mesh(cyl(R+.03,R+.03,.1,48),graphite,bx,cy,0),0,0,X);
    H(mesh(cyl(R+.04,R+.04,1.8,48),graphite,14.85,cy,0),0,0,X);H(mesh(box(1.8,1.1,2.3),darkMat,14.85,2.15,0));
    H(mesh(lathe([[0,0],[1.6,0],[1.6,.08],[1.45,.2],[0,.26]],40),graphite,15.75,cy,0),0,0,-X);
    // velký reflektor uprostřed dýmnice + číselné tabule
    headlamp(16.05,cy+.25,true);for(const z of [-.85,.85]){H(mesh(box(.12,.38,.62),darkMat,16.0,cy-.55,z));H(mesh(new THREE.PlaneGeometry(.56,.3),textPlane(.56,.3,(g,W,Hh)=>{g.fillStyle="#f6f2e4";g.fillRect(0,0,W,Hh);g.fillStyle="#17191d";g.font="900 120px 'Big Shoulders Display','Arial Black',sans-serif";g.textAlign="center";g.textBaseline="middle";g.fillText("10K",W/2,Hh/2+8)},256),16.07,cy-.55,z),0,X,0)}
    // komín, dva dómy, zvon, píšťala, vzduchová čerpadla
    H(mesh(lathe([[0,0],[.75,0],[.58,.14],[.55,.9],[.62,1.05],[0,1.05]],28),darkMat,14.9,cy+R-.15,0));
    for(const x of [8.4,11.2])H(mesh(lathe([[0,0],[1.0,0],[.75,.14],[.7,.62],[.5,.86],[0,.92]],28),bodyMat,x,cy+R-.2,0));
    {const b=H(mesh(lathe([[0,0],[.34,0],[.3,.1],[.22,.36],[.12,.46],[0,.48]],22),brassMat,13.2,cy+R+.18,0),Math.PI,0,0);H(mesh(box(.08,.5,.7),darkMat,13.2,cy+R+.3,0))}
    const whistle=H(mesh(lathe([[.08,0],[.08,.32],[.15,.36],[.15,.7],[0,.78]],16),brassMat,6.2,cy+R-.05,0));LOCO.whistle={x:6.2,y:cy+R+.8};
    for(const z of [-1,1]){H(mesh(cyl(.26,.26,1.3,18),graphite,12.4,cy-.4,z*1.72));H(mesh(cyl(.28,.28,.08,18),chromeMat,12.4,cy+.27,z*1.72));H(mesh(cyl(.04,.04,8.4,8),chromeMat,9.9,cy+.6,z*1.6),0,0,X)}
    for(const z of [-1,1]){H(mesh(box(11,.09,.62),darkMat,10.5,2.42,z*1.66));H(mesh(box(11,.32,.05),trimMat,10.5,2.24,z*1.97));H(mesh(box(11,.035,.055),brassMat,10.5,2.36,z*1.975))}
    wheelSet([[-2.3,.5],[-.8,.5],[.7,.5],[4.6,.6],[6.6,.98,1],[8.5,.98,1],[10.4,.98,1],[12.3,.98,1],[14.35,.55],[15.4,.55]]);
    gear({mx:10.4,my:1.03,dr:.98,cy:1.6,ml:3.2,pl:1.6,cplX:9.45,cplLen:5.9,cyl0:13.6,cyl1:15.2,cylR:.5,cylMat:graphite});
    // velký pluh
    for(let i=-5;i<=5;i++){const sl=mesh(box(.1,1.45,.14),trimMat,16.6-Math.abs(i)*.07,.78,i*.27);sl.rotation.z=-.62;sl.rotation.y=i*.07;loco.add(sl)}H(mesh(box(.2,.16,3.1),chromeMat,16.15,1.4,0));
    buffers(16.0,trimMat);
    LOCO.chim={x:14.9-.4,y:cy+R+1.1};LOCO.steamX=14.4;
  }
  // kužel světla a reflektor (noc)
  const beamGeo=new THREE.ConeGeometry(4,26,20,1,true);beamGeo.translate(0,-13,0);
  const beam=new THREE.Mesh(beamGeo,new THREE.MeshBasicMaterial({color:0xffe2a0,transparent:true,opacity:0,depthWrite:false,blending:THREE.AdditiveBlending,side:THREE.DoubleSide}));beam.position.set(LOCO.lamp.x,LOCO.lamp.y,0);beam.rotation.z=Math.PI/2+.08;loco.add(beam);
  const spot=new THREE.SpotLight(0xffd79a,0,60,.45,.6,1);spot.position.set(LOCO.lamp.x,LOCO.lamp.y,0);spot.target.position.set(40,0,0);loco.add(spot);loco.add(spot.target);
  loco.position.x=-.4;
