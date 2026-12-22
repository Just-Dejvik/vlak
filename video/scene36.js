// Díl 36: rekvizity ve scéně webu (nástupiště, cedule, sněhulák, sobi) + kamera
()=>{
 const S=__G.scene,M=(c,o={})=>new THREE.MeshStandardMaterial(Object.assign({color:c,roughness:.75,metalness:.04},o));
 const me=(g,m,x=0,y=0,z=0,p)=>{const o=new THREE.Mesh(g,m);o.position.set(x,y,z);o.castShadow=o.receiveShadow=true;(p||S).add(o);return o};
 const B=(w,h,d)=>new THREE.BoxGeometry(w,h,d),C=(a,b,h,s=16)=>new THREE.CylinderGeometry(a,b,h,s),Q=(r,a=22,b=16)=>new THREE.SphereGeometry(r,a,b);
 S.traverse(o=>{if(o.isInstancedMesh&&o.geometry.type==="IcosahedronGeometry")o.visible=false});
 const cv=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new THREE.CanvasTexture(c);t.anisotropy=8;return t};
 const snow=M(0xeef3fb,{roughness:.95}),stone=M(0x8d8a94),iron=M(0x23272e,{metalness:.5,roughness:.45}),wood=M(0x7a5236);
 // ---- nástupiště ----
 const P=new THREE.Group();P.visible=false;S.add(P);
 me(B(90,.9,6),stone,0,.45,5.6,P);me(B(90,.14,5.5),snow,0,.95,5.85,P);me(B(90,.16,.5),M(0xd9d4cc),0,.9,2.75,P);
 const glowT=cv(128,128,(g)=>{const r=g.createRadialGradient(64,64,0,64,64,64);r.addColorStop(0,'rgba(255,225,160,1)');r.addColorStop(.25,'rgba(255,205,130,.55)');r.addColorStop(1,'rgba(255,190,110,0)');g.fillStyle=r;g.fillRect(0,0,128,128)});
 for(const x of [-16.5,-3.1,10.5,24]){me(C(.09,.13,5.4),iron,x,3.6,6.4,P);me(C(.3,.36,.18),iron,x,1.05,6.4,P);me(C(.36,.2,.6,6),new THREE.MeshBasicMaterial({color:0xffe2a6}),x,6.55,6.4,P);me(new THREE.ConeGeometry(.5,.4,6),iron,x,7.05,6.4,P);me(Q(.36),snow,x,7.18,6.4,P).scale.y=.35;
   const s=new THREE.Sprite(new THREE.SpriteMaterial({map:glowT,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending}));s.scale.setScalar(4.4);s.position.set(x,6.55,6.6);P.add(s)}
 const lamp=new THREE.PointLight(0xffc27a,1.5,17,1.5);lamp.position.set(-2.4,6.2,7.4);P.add(lamp);
 const signs={};
 const sign=(txt)=>{const g=new THREE.Group();P.add(g);const t=cv(1024,240,(c,w,h)=>{c.fillStyle='#1d3f7d';c.fillRect(0,0,w,h);c.strokeStyle='#eef2f8';c.lineWidth=9;c.strokeRect(15,15,w-30,h-30);c.fillStyle='#fbfcff';c.textAlign='center';c.textBaseline='middle';let f=150;do{c.font=`600 ${f}px IS,sans-serif`;f-=4}while(c.measureText(txt).width>w-110);c.fillText(txt,w/2,h/2+8)});
   me(B(5.5,1.36,.16),iron,0,7.75,3.7,g);const p=me(new THREE.PlaneGeometry(5.4,1.27),new THREE.MeshStandardMaterial({map:t,roughness:.45,emissiveMap:t,emissive:0xffffff,emissiveIntensity:.28}),0,7.75,3.79,g);
   for(const x of [-2.5,2.5])me(C(.08,.08,7.4),iron,x,4.4,3.68,g);const sn=me(Q(1),snow,0,8.44,3.72,g);sn.scale.set(2.72,.17,.2);g.visible=false;signs[txt]=g;return g};
 sign('BRNO');sign('TVOJE MĚSTO');
 // sněhulák s kufrem čeká na vlak
 const SM=new THREE.Group();SM.position.set(1.15,1.02,5.3);P.add(SM);const sb=new THREE.Group();SM.add(sb);
 me(Q(.72),snow,0,.62,0,sb).scale.y=.92;me(Q(.52),snow,0,1.5,0,sb);const hd=new THREE.Group();hd.position.y=2.2;sb.add(hd);me(Q(.38),snow,0,0,0,hd);
 const coal=M(0x17171b);for(const x of [-.13,.13])me(Q(.048),coal,x,.09,.345,hd);const nose=me(new THREE.ConeGeometry(.07,.5,10),M(0xe8792b),0,-.02,.55,hd);nose.rotation.x=Math.PI/2;
 for(let i=0;i<5;i++)me(Q(.028),coal,-.14+i*.07,-.15-(i===0||i===4?-.03:0),.335,hd);
 me(C(.44,.46,.07,20),M(0x2a2d36),0,.3,0,hd);me(C(.3,.31,.42,20),M(0x2a2d36),0,.52,0,hd);me(C(.312,.312,.09,20),M(0xb3202a),0,.38,0,hd);
 const sc=me(new THREE.TorusGeometry(.38,.11,10,24),M(0xb3202a,{roughness:.95}),0,1.87,0,sb);sc.rotation.x=Math.PI/2;me(B(.2,.62,.09),M(0xb3202a,{roughness:.95}),.24,1.55,.44,sb).rotation.z=.1;
 const armL=new THREE.Group();armL.position.set(-.45,1.62,.05);sb.add(armL);const a1=me(C(.03,.04,.85,6),wood,-.33,.14,0,armL);a1.rotation.z=1.15;const armR=new THREE.Group();armR.position.set(.45,1.62,.05);sb.add(armR);const a2=me(C(.03,.04,.85,6),wood,.33,.14,0,armR);a2.rotation.z=-1.15;
 for(const y of [1.4,1.62])me(Q(.045),coal,0,y,.5,sb);
 const kf=new THREE.Group();kf.position.set(-1.05,1.02,5.5);P.add(kf);me(B(.95,.66,.34),M(0x8a5a34,{roughness:.6}),0,.36,0,kf);for(const x of [-.26,.26])me(B(.08,.68,.36),M(0x5b3820),x,.36,0,kf);const hh=me(new THREE.TorusGeometry(.13,.03,8,16,Math.PI),M(0x5b3820),0,.7,0,kf);
 // ---- sobi ----
 const D=[];const fur=M(0x8b5e3c,{roughness:.95}),lite=M(0xcdb08a,{roughness:.95}),ant=M(0xd9c6a0);
 for(let i=0;i<4;i++){const d=new THREE.Group();d.visible=false;S.add(d);const b=me(Q(.5),fur,0,1.42,0,d);b.scale.set(1.55,.86,.74);const r=me(Q(.42),lite,-.66,1.5,0,d);r.scale.set(.6,.8,.8);
   const n=me(C(.2,.31,.95),fur,.82,1.92,0,d);n.rotation.z=-.62;me(Q(.27),lite,.78,1.75,0,d).scale.set(.9,1.25,.95);const h=new THREE.Group();h.position.set(1.15,2.38,0);d.add(h);const s1=me(Q(.24),fur,0,0,0,h);s1.scale.set(1.15,.92,.86);const m=me(Q(.17),lite,.27,-.09,0,h);m.scale.set(1.2,.85,.9);
   me(Q(i===0?.09:.06),i===0?new THREE.MeshStandardMaterial({color:0xff2a20,emissive:0xff2010,emissiveIntensity:1.3}):coal,.47,-.05,0,h);for(const z of [-.17,.17]){me(Q(.035),coal,.12,.06,z*1.15,h);const e=me(new THREE.ConeGeometry(.07,.26,8),fur,-.1,.17,z*1.35,h);e.rotation.x=z>0?1.1:-1.1;
     const A=(x,y,zz,rx,rz,l)=>{const q=me(C(.018,.03,l,6),ant,x,y,zz,h);q.rotation.set(rx,0,rz)};const k=z>0?1:-1;A(-.1,.48,k*.24,k*.42,.25,.62);A(-.12,.88,k*.36,k*.1,-.45,.5);A(.06,.62,k*.3,k*.3,-.9,.3);A(-.3,.8,k*.36,k*.3,.9,.28)}
   const L=[];for(const [x,z] of [[.5,.2],[.5,-.2],[-.55,.2],[-.55,-.2]]){const g=new THREE.Group();g.position.set(x,1.15,z);d.add(g);me(C(.1,.07,.62,8),fur,0,-.28,0,g);const kn=new THREE.Group();kn.position.y=-.56;g.add(kn);me(C(.055,.045,.55,8),fur,0,-.25,0,kn);me(C(.07,.08,.12,8),coal,0,-.53,0,kn);L.push([g,kn])}
   me(Q(.13),lite,-.86,1.68,0,d);d.userData={};d.__L=L;d.__h=h;D.push(d)}

 // ---- překlápěcí tabule ----
 const bd=new THREE.Group();bd.visible=false;S.add(bd);const RW=8,CL=11,bw=1100,bh=1180,bc=document.createElement('canvas');bc.width=bw;bc.height=bh;const bg=bc.getContext('2d'),bt=new THREE.CanvasTexture(bc);bt.anisotropy=8;
 me(B(6.5,6.95,.5),iron,0,0,-.27,bd);const face=me(new THREE.PlaneGeometry(6.2,6.65),new THREE.MeshBasicMaterial({map:bt,toneMapped:false}),0,0,.0,bd);face.castShadow=false;
 const bs=me(Q(1),snow,0,3.55,-.25,bd);bs.scale.set(3.3,.26,.36);for(const x of [-2.6,2.6])me(C(.11,.11,7),iron,x,-5.6,-.3,bd);
 const AB="ABCDEFHIJKLMNOPRSTUVYZČŘŠŽ",rnd=(a,b,c)=>AB[Math.abs(Math.floor(Math.sin(a*12.9+b*78.2+c*37.7)*43758))%AB.length];
 const ctr=x=>{const p=Math.floor((CL-x.length)/2);return(' '.repeat(p)+x).padEnd(CL,' ')};
 const SEQ={b1:[[-9,['OSTRAVA','PLZEŇ','OLOMOUC','KLADNO','ZLÍN','TÁBOR','OPAVA','CHEB']],[.0,['BRNO','LIBEREC','JIHLAVA','MOST','PÍSEK','KARVINÁ','TRUTNOV','BŘECLAV']],[.95,['PARDUBICE','DĚČÍN','PŘEROV','KOLÍN','HAVÍŘOV','TEPLICE','ZNOJMO','TŘEBÍČ']],[1.72,Array(8).fill('PRAHA')]],
  b2:[[-9,Array(8).fill('PRAHA')],[.0,['','','','TVOJE MĚSTO','','','','']],[1.0,['NYMBURK','','','TVOJE MĚSTO','','ČÁSLAV','','']],[1.22,['NYMBURK','MĚLNÍK','','TVOJE MĚSTO','','ČÁSLAV','','BEROUN']],[1.42,['NYMBURK','MĚLNÍK','PODĚBRADY','TVOJE MĚSTO','KUTNÁ HORA','ČÁSLAV','RAKOVNÍK','BEROUN']]]};
 const drawBoard=(k,t)=>{const q=SEQ[k],g=bg;g.fillStyle='#0e1118';g.fillRect(0,0,bw,bh);const cw=94,ch=134,ox=(bw-cw*CL)/2,oy=(bh-ch*RW)/2;g.textAlign='center';g.textBaseline='middle';g.font='600 96px IS,sans-serif';
  for(let r=0;r<RW;r++)for(let c=0;c<CL;c++){let cur=' ',prev=' ',f=1;
    for(const [t0,rows] of q){const ch1=ctr(rows[r])[c],old=cur;if(ch1===old&&f>=1)continue;const st=t0+c*.022+r*.028,n=ch1===' '?2:4,u=(t-st)/.062;if(u<0)continue;const i=Math.floor(u);
      if(i>=n){cur=ch1;prev=ch1;f=1}else{prev=i===0?old:rnd(r,c,i-1);cur=i===n-1?ch1:rnd(r,c,i);f=u-i;break}}
    const x=ox+c*cw+4,y=oy+r*ch+5,w=cw-8,h=ch-10,red=k==='b2'&&r===3&&t>.05+c*.022,m=y+h/2;
    const half=(chr,top,sq,sh)=>{g.save();g.beginPath();g.translate(0,m);g.scale(1,sq);g.translate(0,-m);g.rect(x,top?y:m,w,h/2);g.clip();g.fillStyle=red?(top?'#c3242e':'#ae1d27'):(top?'#2a2f3a':'#232832');g.fillRect(x,y,w,h);g.fillStyle='#fbf8f1';g.fillText(chr,x+w/2,m+5);if(sh){g.fillStyle=`rgba(0,0,0,${sh})`;g.fillRect(x,y,w,h)}g.restore()};
    if(f>=1){half(cur,true,1,0);half(cur,false,1,0)}else{half(cur,true,1,0);half(prev,false,1,.12);if(f<.5)half(prev,true,Math.max(.02,1-f*2),f*.7);else half(cur,false,Math.max(.02,f*2-1),(1-f)*.6)}
    g.fillStyle='#0a0c11';g.fillRect(x-4,m-1.5,w+8,3)}
  bt.needsUpdate=true};
 const K=t=>t<=0?0:t>=1?1:t*t*(3-2*t),mix=(a,b,u)=>a+(b-a)*u;
 const TR=[];S.traverse(o=>{if(o.isMesh&&/Cone/.test(o.geometry.type)&&o.userData.__p36!==1){const v=new THREE.Vector3();o.getWorldPosition(v);if(o.isInstancedMesh||(v.z<-3&&v.z>-24&&v.y<6))TR.push(o)}});console.log('TREES',TR.length,TR.filter(o=>o.isInstancedMesh).length);window.H36={S,M,me,B,C,Q,cv,snow,iron,wood,coal,sign,rnd,lamp,TR,glowT};window.R36={P,bd,signs,SM,sb,hd,armL,armR,D,K,mix,t0:0,trav0:0,fn:null};
 // ruční kamera: jemné chvění
 window.__camOv=(cam,dt,travel)=>{const R=window.R36;if(!R.fn)return;const t=(performance.now()-R.t0)/1000;if(R.trav0===null)R.trav0=travel;const o=R.fn(t,travel-R.trav0);
   const h=o.h??1,sx=(Math.sin(t*1.7+.4)*.5+Math.sin(t*3.1+1.2)*.3+Math.sin(t*5.3)*.12)*.05*h,sy=(Math.sin(t*2.1+2)*.5+Math.sin(t*3.9)*.3)*.04*h;
   if(cam.fov!==o.fov||cam.near!==.1){cam.fov=o.fov;cam.updateProjectionMatrix()}cam.position.set(o.p[0]+sx,o.p[1]+sy,o.p[2]);cam.lookAt(o.l[0]+sx*.4,o.l[1]+sy*.4,o.l[2])};
 window.SHOT36=(name)=>{const R=window.R36,sl=__G.slots;R.P.visible=false;R.bd.visible=false;R.D.forEach(d=>d.visible=false);Object.values(R.signs).forEach(s=>s.visible=false);sl.forEach(s=>{if(s.xmF)s.xmF.visible=true});R.sb.rotation.set(0,0,0);R.sb.position.y=0;
   R.SM.visible=true;R.t0=performance.now();R.trav0=null;const SX=1.35,BX=-20.6;lamp.intensity=name[0]==='b'?.25:1.5;TR.forEach(o=>o.visible=name!=='deer');
   const FN={
    santa(t){window.__spd=1.25;const u=K(t/3);return{p:[mix(5.6,3.6,u),mix(4.9,5.5,u),mix(9.2,7.4,u)],l:[SX+mix(.25,.05,u),mix(4.95,5.1,u),.3],fov:34}},
    pass(t,d){window.__spd=1.75;R.P.visible=true;R.signs['BRNO'].visible=true;const x=SX+11*1.75*.72-d;R.P.position.x=x;const rel=SX-x;const look=Math.max(-1,Math.min(1,rel/7));
      R.SM.rotation.y=Math.PI+.35;R.hd.rotation.y=-look*1.15;R.armL.rotation.z=.2+Math.sin(t*13)*.45*(t<.95?1:0);R.armR.rotation.z=t<.95?0:.9;R.sb.rotation.x=t>1.05?.12*K((t-1.05)/.3):0;return{p:[x+.5,3.3,19.5],l:[x+.05,4.85,3],fov:41,h:1.6}},
    deer(t){window.__spd=0;const g=t*10,OX=9;R.D.forEach((d,i)=>{d.visible=true;const x=OX-1.6+g-i*2.7-(i%2)*.7,z=-12-i*1.35-g*.26,ph=t*15+i*1.4;d.position.set(x,Math.max(0,Math.sin(ph))*.55,z);d.rotation.set(0,.26,Math.cos(ph)*.12);d.scale.setScalar(1.15);
        d.__L.forEach(([a,k],j)=>{const f=j<2,q=ph+(j%2)*.5+(f?0:2.4);a.rotation.z=Math.sin(q)*.95;k.rotation.z=(f?-1:-1)*Math.max(0,Math.cos(q))*1.15});d.__h.rotation.z=Math.sin(ph+1)*.1});
      return{p:[OX+1.5+t*2,1.5,-2.6],l:[OX+.6+t*6.4,3.1,-16],fov:42,h:2}},
    lights(t){window.__spd=1;sl.forEach(s=>{if(s.xmF)s.xmF.visible=t>.12+(6-Math.min(6,Math.abs(s.n-0)))*0+Math.max(0,s.n-2)*.2});const u=K(t/1.9);return{p:[mix(-24,-33,u),mix(5.2,6.2,u),mix(17,21,u)],l:[mix(-31,-46,u),3.3,0],fov:44}},
    front(t){window.__spd=1.2;const u=t/1.35;return{p:[mix(31,28.5,u),mix(1.7,2.1,u),mix(5.6,4.8,u)],l:[17.5,3.35,0],fov:37,h:1.4}},
    b1(t){window.__spd=0;R.P.visible=R.bd.visible=true;R.P.position.x=BX-3.7;R.bd.position.set(BX,7.15,4.6);R.SM.visible=false;drawBoard('b1',t);const u=t/2.8,pu=K((t-1.95)/.35);return{p:[BX-.9+u*.5,6.0,21.2-u*.9-pu*.7],l:[BX,5.75,4.6],fov:41}},
    b2(t){window.__spd=0;R.P.visible=R.bd.visible=true;R.P.position.x=BX-3.7;R.bd.position.set(BX,7.15,4.6);R.SM.visible=false;drawBoard('b2',t);const u=K(t/2.75);return{p:[BX+3.6-u*1.4,5.6,20.4-u*.3],l:[BX+.12,5.85,4.6],fov:41}},
    stop(t,d){const T=1.9;window.__spd=t<T?1.15*(1-t/T):0;R.P.visible=true;R.signs['TVOJE MĚSTO'].visible=true;const x=SX+.95+11*1.15*T/2-d;R.P.position.x=x;const j=t>1.75?Math.abs(Math.sin((t-1.75)*7.5))*.42:0;
      R.SM.rotation.y=Math.PI+.75;R.sb.position.y=j;R.hd.rotation.y=.2;R.armL.rotation.z=-.5+Math.sin(t*12)*.5;R.armR.rotation.z=.5-Math.sin(t*12)*.5;const u=K((t-.3)/3.3);return{p:[x+mix(1.6,.1,u),mix(3.3,4.0,u),mix(21,17.9,u)],l:[x+mix(.1,-.1,u),mix(4.9,5.1,u),3],fov:41}},
   };R.fn=FN[name]};
}
