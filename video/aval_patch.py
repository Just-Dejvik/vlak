# Přidá na web event Lavina: zasypaný konec vlaku, kopání lopatou, odznak Horský záchranář.
import sys
P = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(P).read()

def sub(a, b, cnt=1):
    global s
    n = s.count(a)
    assert n >= 1, ("NENALEZENO", a[:120])
    if cnt == 1:
        assert n == 1, ("VÍCEKRÁT", n, a[:120])
    s = s.replace(a, b, cnt if cnt else -1)

SNOWSVG = '<svg class="fl" viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><g fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round"><path d="M12 2v20M3.3 7l17.4 10M3.3 17L20.7 7"/><path d="M9 3.5l3 2.5 3-2.5M9 20.5l3-2.5 3 2.5M3.6 10.6l3.7.4.9-3.6M20.4 13.4l-3.7-.4-.9 3.6M3.6 13.4l3.7-.4.9 3.6M20.4 10.6l-3.7.4-.9-3.6"/></g></svg>'
SPK_ON = '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path d="M4 9h4l5-4v14l-5-4H4z" fill="#fff"/><path d="M16 8.5a5 5 0 010 7M18.5 6a8.5 8.5 0 010 12" stroke="#fff" stroke-width="2" fill="none" stroke-linecap="round"/></svg>'
SPK_OFF = '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path d="M4 9h4l5-4v14l-5-4H4z" fill="#fff"/><path d="M16.5 9.5l5 5M21.5 9.5l-5 5" stroke="#fff" stroke-width="2" stroke-linecap="round"/></svg>'

# ---------------------------------------------------------------- CSS
css_start = s.index("#rescue{position:fixed;")
css_end = s.index(".coal-pill.rs{background")
av_css = s[css_start:css_end].replace("#rescue", "#aval").replace("#rTot", "#aTot").replace("#rGoal", "#aGoal").replace("#rRope", "#aDig").replace("#ffd27a", "#a8e2ff")
av_css = av_css.replace("cursor:grab", "cursor:pointer")
av_css += """#aval .r-sheet{background:linear-gradient(rgba(14,26,38,0),rgba(14,26,38,.95) 7%,#0e1a26)}
#aval .r-top{background:linear-gradient(rgba(14,26,38,.97),rgba(14,26,38,.88) 70%,rgba(14,26,38,0))}
#aval .c-bar i{background:linear-gradient(90deg,#5fb7ee,#d9f2ff)!important}
#aval .c-sub b{color:#fff}#aval .c-sub .mine{display:block;color:#a8e2ff;font-weight:700;margin-top:2px}
#aval .a-tap{position:absolute;left:29%;top:44%;width:74px;height:74px;margin:-37px 0 0 -37px;border-radius:50%;border:3px solid rgba(255,255,255,.9);pointer-events:none;animation:aTap 1.1s ease-out infinite}
@keyframes aTap{0%{transform:scale(.55);opacity:1}100%{transform:scale(1.5);opacity:0}}
#aval .a-hint{position:absolute;left:29%;top:62%;transform:translateX(-50%);font:700 .9rem var(--body);pointer-events:none;text-shadow:0 2px 6px #000;white-space:nowrap}
#aval .a-slow{position:absolute;left:29%;top:12px;transform:translateX(-50%);background:rgba(255,255,255,.92);color:#123;border-radius:999px;padding:5px 12px;font:700 .8rem var(--body);pointer-events:none;opacity:0;transition:opacity .25s;white-space:nowrap}
#aval .a-slow.on{opacity:1}
#aval .c-x svg{display:block;margin:auto}
#aval #aDig:focus{outline:none}
#aval .c-pop{color:#fff;text-shadow:0 0 12px rgba(120,200,255,.95)}
.coal-pill.av{background:linear-gradient(135deg,#2f7fb8,#6cc4f0);box-shadow:0 8px 24px rgba(0,0,0,.3),inset 0 0 0 1px rgba(220,245,255,.6)}
.coal-pill.av .tm{color:#fff;background:rgba(0,0,0,.18)}
.coal-pill.av svg.fl{display:block}
.coal-pill.av.on{animation:avGlow 1.4s ease-in-out infinite}@keyframes avGlow{50%{box-shadow:0 8px 30px rgba(140,210,255,.75),inset 0 0 0 1px rgba(255,255,255,.95)}}
"""
s = s[:css_end] + av_css + s[css_end:]

# ---------------------------------------------------------------- globální stav
sub("const RS={total:0,players:0,top:[],shown:0};", """const RS={total:0,players:0,top:[],shown:0};
// Lavina: zasypané vagóny od čísla ev.from; vyhrabávají se popořadě do ev.peakAt (vagóny přidané později až na konec)
const AVS={total:0,players:0,top:[],shown:0,mineSrv:0};
function avalEv(){const e=S.coal;return e&&e.kind==="avalanche"?e:null}
function avalOn(){const e=avalEv();return!!e&&!e.done&&Date.now()>=e.start&&Date.now()<e.end}
function avalRange(){const e=avalEv()||{};const from=Math.max(1,Math.round(e.from||6));return{from,last:Math.max(from,Math.round(e.peakAt||from))}}
// desetinné číslo vagónu, kde začíná sníh: vagóny n < F jsou vyhrabané, vagón ⌊F⌋ je vyhrabaný napůl
function avalF(){const e=avalEv();if(!e)return 1e9;const {from,last}=avalRange();const p=Math.min(.9999,Math.max(0,AVS.shown/Math.max(1,e.goal)));return from+(last-from+1)*p}
function avalBuried(n){if(!avalOn())return 0;const {from}=avalRange();if(n<from)return 0;return Math.max(0,Math.min(1,n-avalF()+1))}
function shovelsTo(n){const e=avalEv();if(!e)return 0;const {from,last}=avalRange();if(n<from)return 0;if(n>last)return Math.max(0,e.goal-AVS.shown);return Math.max(0,Math.ceil((n+1-from)/(last-from+1)*e.goal)-AVS.shown)}
function isAlpine(nick){return!!nick&&(S.alpine||[]).map(x=>String(x).toLowerCase()).includes(String(nick).toLowerCase())}""")
sub("const e=rescueOn()?rescueEv():null;return e&&e.peakAt?Math.min(p,e.peakAt):p};",
    "const e=rescueOn()?rescueEv():avalOn()?avalEv():null;return e&&e.peakAt?Math.min(p,e.peakAt):p};")

# uhelný event je jen kind "coal" (nebo bez kind)
sub('const coalEv=()=>S.coal&&S.coal.kind!=="rescue"?S.coal:null;', 'const coalEv=()=>S.coal&&(!S.coal.kind||S.coal.kind==="coal")?S.coal:null;')
sub('const c=ADMIN_COAL||{};const ev=c.ev&&c.ev.kind!=="rescue"?c.ev:null;', 'const c=ADMIN_COAL||{};const ev=c.ev&&(!c.ev.kind||c.ev.kind==="coal")?c.ev:null;')
sub("function renderCoalPill(){\n  if(rescueEv())return renderRescuePill();", "function renderCoalPill(){\n  if(avalEv())return renderAvalPill();\n  if(rescueEv())return renderRescuePill();")

# ---------------------------------------------------------------- pilulka, načítání průběhu, panel
AVJS = r"""
const SNOWSVG='__SNOWSVG__';
function avalPct(ev){const v=Math.min(100,AVS.shown/Math.max(1,ev.goal)*100);return v>=10||v===0?Math.floor(v)+" %":v.toFixed(1).replace(".",",")+" %"}
function renderAvalPill(){
  let el=$("#coalPill");const ev=avalEv();const recent=ev&&(!ev.done||Date.now()<(ev.doneAt||0)+36*3600e3)&&Date.now()>=ev.start&&(ev.done||Date.now()<ev.end);
  if(!ONLINE||!ev||!recent||$("#game").hidden){if(el)el.hidden=true;return}
  if(!el){el=document.createElement("button");el.id="coalPill";el.type="button";el.className="coal-pill";$("#game").appendChild(el)}
  el.onclick=()=>openAval();el.hidden=false;const act=avalOn();
  const html=act?`${SNOWSVG}<b>Vyhrab vlak!</b><span class="tm">${avalPct(ev)}</span>`:`${SNOWSVG}<b>Vlak vyhrabán!</b><span class="tm">výsledky</span>`;
  if(el.innerHTML!==html)el.innerHTML=html;el.classList.toggle("on",act);el.classList.remove("rs");el.classList.add("av");
}
// průběh se načítá i se zavřeným panelem, aby sníh mizel živě
let avLast=0;setInterval(async()=>{const ev=avalEv();if(!ONLINE||!ev||document.hidden)return;if(ev.done&&AVS.shown>=ev.goal)return;if(Date.now()-avLast<(AO&&AO.isOpen()?2500:6000))return;avLast=Date.now();
  try{const me=myTicket&&myTicket.nick?"?me="+encodeURIComponent(myTicket.nick):"";const r=await api("/api/coal"+me);
    if(r.ev&&r.ev.kind==="avalanche"&&r.ev.id===ev.id){S.coal=Object.assign(S.coal||{},r.ev);AVS.total=Math.max(AVS.total,r.total);AVS.players=r.players;AVS.top=r.top||[];if(typeof r.mine==="number")AVS.mineSrv=Math.max(AVS.mineSrv||0,r.mine);AVS.shown=Math.max(AVS.shown,AVS.total);if(S.coal.done)AVS.shown=Math.max(AVS.shown,S.coal.goal);if(AO&&AO.isOpen())AO.render()}}catch(e){}},1000);
let AO=null,AV_REOPEN=false;
function openAval(){if(!AO)AO=avalGame();AO.open()}
function avalGame(){
  const root=document.createElement("div");root.id="aval";root.hidden=true;
  root.innerHTML=`<div class="r-top"><button class="c-x" type="button" id="aX" aria-label="Zavřít"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M5 5l14 14M19 5L5 19" stroke="#fff" stroke-width="2.6" stroke-linecap="round"/></svg></button><div class="r-t"><span class="c-ey">Lavina</span><b>Vyhrab vlak ze sněhu!</b></div><button class="c-x" type="button" id="aSnd" aria-label="Zvuk"></button></div>
    <div class="r-sheet"><div class="r-prog"><div class="c-row"><span id="aTot">0</span><span id="aGoal">/ 0 lopat</span><span class="c-pl" id="aPl"></span></div><div class="c-bar"><i id="aBar"></i></div><div class="c-sub" id="aSub"></div></div>
      <div class="r-main"><canvas id="aDig" aria-label="Závěj sněhu. Klepni a odhážeš lopatu sněhu."></canvas><div class="r-side"><div class="c-me"><span>Tvoje lopaty</span><b id="aMe">0</b></div><ol class="r-top5" id="aTop"></ol></div>
      <div class="a-tap" id="aTap"></div><div class="a-hint" id="aHint">Klepej a kopej</div><div class="a-slow" id="aSlow">Lopata se nestíhá, kopej pomaleji</div></div></div>
    <div class="c-msg" id="aMsg" hidden></div>`;
  document.body.appendChild(root);const q=x=>root.querySelector(x);const cv=q("#aDig"),g=cv.getContext("2d");
  let open=false,pend=0,inflight=0,sending=false,mine=0,last=0,hintGone=false,digs=0,ended=false,dig=0,slowT=0;
  // stejný rozpočet jako server (3,5 lopaty za sekundu, prvních 15 hned, naspořit max 30): co by server odmítl, ani nepočítáme
  let tok=15,tokT=performance.now();
  const chunks=[];
  let snd=(()=>{try{return localStorage.getItem("vf.coal.snd")!=="0"}catch(e){return true}})(),AC=null;
  const sndIcon=()=>{q("#aSnd").innerHTML=snd?'__SPK_ON__':'__SPK_OFF__'};sndIcon();
  q("#aSnd").onclick=e=>{e.stopPropagation();snd=!snd;sndIcon();try{localStorage.setItem("vf.coal.snd",snd?"1":"0")}catch(_){}};
  q("#aX").onclick=e=>{e.stopPropagation();close()};
  function sDig(){if(!snd)return;try{AC=AC||new (window.AudioContext||window.webkitAudioContext)();const a=AC;if(a.state==="suspended")a.resume();
    const len=Math.floor(a.sampleRate*.16),buf=a.createBuffer(1,len,a.sampleRate),d=buf.getChannelData(0);for(let i=0;i<len;i++){const u=i/len;d[i]=(Math.random()*2-1)*Math.pow(1-u,2.2)*(u<.04?u/.04:1)}
    const src=a.createBufferSource();src.buffer=buf;const f=a.createBiquadFilter();f.type="bandpass";f.frequency.value=1400+Math.random()*900;f.Q.value=.9;const gg=a.createGain();gg.gain.value=.5;src.connect(f);f.connect(gg);gg.connect(a.destination);src.start()}catch(e){}}
  const can=()=>ONLINE&&myTicket&&myTicket.token&&avalOn()&&!ended;
  function digOnce(px,py){if(!can()){showMsg();return}
    const now=performance.now();tok=Math.min(30,tok+(now-tokT)/1000*3.5);tokT=now;
    if(tok<1){slowT=now;q("#aSlow").classList.add("on");return}
    tok-=1;pend++;digs++;dig=1;sDig();if(navigator.vibrate)try{navigator.vibrate(8)}catch(e){}
    if(!hintGone&&digs>=2){hintGone=true;q("#aHint").hidden=true;q("#aTap").hidden=true}
    const w=cv.clientWidth,h=cv.clientHeight;for(let i=0;i<9;i++)chunks.push({x:w*.5+(Math.random()-.5)*w*.25,y:h*.62,vx:(Math.random()*.9+.35)*w*1.6*(Math.random()<.25?-1:1),vy:-(Math.random()*.7+.75)*h*2.1,r:3+Math.random()*7,t:0});
    const r=cv.getBoundingClientRect();const p=document.createElement("div");p.className="c-pop";p.textContent="+1";p.style.left=(r.left+(px??r.width/2)-10)+"px";p.style.top=(r.top+(py??r.height*.35)-30)+"px";root.appendChild(p);setTimeout(()=>p.remove(),850);
    AVS.shown=Math.max(AVS.shown,AVS.total)+1;render()}
  cv.addEventListener("pointerdown",e=>{e.preventDefault();const r=cv.getBoundingClientRect();digOnce(e.clientX-r.left,e.clientY-r.top)});
  root.addEventListener("touchmove",e=>{if(e.target===cv)e.preventDefault()},{passive:false});
  root.addEventListener("keydown",e=>{if(open&&(e.key===" "||e.key==="Enter")&&e.target===cv){e.preventDefault();digOnce()}});cv.tabIndex=0;
  function draw(now){if(!open)return;requestAnimationFrame(draw);const dt=Math.min(.05,(now-last)/1000);last=now;dig=Math.max(0,dig-dt*4.5);
    if(slowT&&now-slowT>1400){slowT=0;q("#aSlow").classList.remove("on")}
    const w=cv.clientWidth,h=cv.clientHeight,dpr=Math.min(2,devicePixelRatio||1);if(cv.width!==Math.round(w*dpr)){cv.width=Math.round(w*dpr);cv.height=Math.round(h*dpr)}
    g.setTransform(dpr,0,0,dpr,0,0);g.clearRect(0,0,w,h);
    // závěj
    const by=h*.66;const gr=g.createLinearGradient(0,by-h*.3,0,h);gr.addColorStop(0,"#ffffff");gr.addColorStop(.55,"#dcebf7");gr.addColorStop(1,"#a9c6de");g.fillStyle=gr;
    g.beginPath();g.moveTo(0,h);g.lineTo(0,by+h*.08);for(let i=0;i<=24;i++){const x=i/24*w;const y=by-Math.sin(i/24*Math.PI)*h*.2-Math.sin(i*1.7)*4-Math.cos(i*.9)*3;g.lineTo(x,y)}g.lineTo(w,h);g.closePath();g.fill();
    g.fillStyle="rgba(255,255,255,.75)";for(let i=0;i<14;i++){const x=(i*73%97)/97*w,y=by-h*.06+(i*31%17)/17*h*.25;g.beginPath();g.arc(x,y,1.3,0,7);g.fill()}
    // lopata: nabírá při klepnutí
    const a=-.75+Math.sin(now/600)*.04+(dig>.5?(1-dig)*1.1:dig*1.1)*-.9,px=w*.56,py=by-h*.02;
    g.save();g.translate(px,py);g.rotate(a);const L=Math.min(w,h)*.62;
    g.fillStyle="#8a5a2b";g.fillRect(-4,-L,8,L*.82);g.fillStyle="#3b2a1a";g.fillRect(-14,-L-6,28,10);
    g.fillStyle="#9aa6b2";g.beginPath();g.moveTo(-L*.13,-L*.2);g.lineTo(L*.13,-L*.2);g.lineTo(L*.11,L*.08);g.quadraticCurveTo(0,L*.15,-L*.11,L*.08);g.closePath();g.fill();
    g.strokeStyle="#6b7782";g.lineWidth=2;g.stroke();if(dig>.2){g.fillStyle="#fff";g.beginPath();g.ellipse(0,-L*.08,L*.12,L*.07,0,0,7);g.fill()}g.restore();
    // odhozené kusy sněhu
    for(let i=chunks.length-1;i>=0;i--){const c=chunks[i];c.t+=dt;c.vy+=h*5.5*dt;c.x+=c.vx*dt*.35;c.y+=c.vy*dt*.35;if(c.t>1.1||c.y>h+20){chunks.splice(i,1);continue}
      g.globalAlpha=Math.max(0,1-c.t/1.1);g.fillStyle="#fff";g.beginPath();g.arc(c.x,c.y,c.r,0,7);g.fill();g.globalAlpha=1}}
  async function flush(){if(sending||!pend||!can())return;const ev=avalEv();const n=Math.min(pend,60);pend-=n;inflight=n;sending=true;
    try{const r=await api("/api/coal",{method:"POST",headers:{"x-ticket-token":myTicket.token},body:{nick:myTicket.nick,n,ev:ev.id}});inflight=0;
      AVS.total=Math.max(AVS.total,r.total);AVS.shown=Math.max(AVS.total+pend,AVS.shown-(n-(r.added||0)));mine=r.mine;AVS.mineSrv=r.mine;
      if(r.done&&!ev.done){ev.done=true;ev.doneAt=Date.now();AVS.shown=Math.max(AVS.shown,ev.goal);toast("Vlak je vyhrabaný! Díky všem kopáčům.");showMsg()}}
    catch(e){inflight=0;if(e.status===409){ended=true;showMsg(e.message)}else if(e.status===403||e.status===404)showMsg(e.message);else pend+=n}
    finally{sending=false;render()}}
  function render(){const ev=avalEv();if(!ev)return;const tot=Math.min(Math.max(AVS.shown,AVS.total),ev.goal);q("#aTot").textContent=fmt(tot);q("#aGoal").textContent=`/ ${fmt(ev.goal)} lopat`;
    q("#aBar").style.width=Math.min(100,tot/ev.goal*100)+"%";q("#aPl").textContent=AVS.players?`${fmt(AVS.players)} kopáčů`:"";
    let mineTxt="";const w=myTicket&&+myTicket.wagon;
    if(!ev.done&&w>0){const {from,last}=avalRange();if(w<from)mineTxt=`Tvůj vagon № ${fmt(w)} lavina nezasypala.`;else if(avalBuried(w)<=0)mineTxt=`Tvůj vagon № ${fmt(w)} už je venku!`;else if(w>last)mineTxt=`Tvůj vagon № ${fmt(w)} je úplně vzadu, vyhrabeme ho jako poslední.`;else mineTxt=`Do tvého vagonu № ${fmt(w)} zbývá ${fmt(shovelsTo(w))} lopat.`}
    q("#aSub").innerHTML=ev.done?`<b>Vlak je vyhrabaný!</b> Jedeme dál přes hory.`:`Dokud vlak nevyhrabeme, <b>nepojede dál</b>. Top 5 kopáčů dostane odznak <b>Horský záchranář</b>.${mineTxt?`<span class="mine">${mineTxt}</span>`:""}`;
    q("#aMe").textContent=fmt(Math.max(mine,AVS.mineSrv||0)+pend+inflight);const me=myTicket&&myTicket.nick;
    q("#aTop").innerHTML=(AVS.top||[]).slice(0,5).map(([n,c])=>`<li${n&&n===me?' class="me"':""}>${n?"@"+esc(n):"anonym"}<span>${fmt(c)}</span></li>`).join("")}
  function showMsg(err){const m=q("#aMsg");const ev=avalEv();
    if(err)m.innerHTML=`<h3>Jejda</h3><p>${esc(err)}</p><button class="btn" type="button" data-c="x">Zavřít</button>`;
    else if(ev&&ev.done)m.innerHTML=`<h3>Vlak je vyhrabaný!</h3><p>Společně jsme odházeli ${fmt(Math.max(AVS.total,ev.goal))} lopat sněhu. Díky všem!</p>${(AVS.top||[]).length?`<p style="margin:0 0 4px"><b>Nejlepší kopáči</b></p><ol>${AVS.top.slice(0,5).map(([n,c])=>`<li>${n?"@"+esc(n):"anonym"} · ${fmt(c)}</li>`).join("")}</ol>`:""}<button class="btn" type="button" data-c="x">Zpět do vlaku</button>`;
    else if(ev&&!avalOn())m.innerHTML=`<h3>Lavina skončila</h3><p>Vlak už je volný a jede dál.</p><button class="btn" type="button" data-c="x">Zpět do vlaku</button>`;
    else if(!myTicket||!myTicket.token)m.innerHTML=`<h3>Jen pro cestující</h3><p>Kopat můžou lidi s jízdenkou. Nastup a pomoz vlak vyhrabat, nástup trvá pár vteřin.</p><button class="btn primary" type="button" data-c="board">Nastoupit do vlaku</button>`;
    else{m.hidden=true;return}
    m.hidden=false;m.querySelectorAll("[data-c]").forEach(b=>b.onclick=e=>{e.stopPropagation();const c=b.dataset.c;if(c==="board"){AV_REOPEN=true;close();openBoarding()}else{if(err)m.hidden=true;else close()}})}
  let iv=null;
  function openA(){open=true;root.hidden=false;document.body.classList.add("rs-open");q("#aMsg").hidden=true;ended=false;if(typeof Game!=="undefined"&&Game.avalView)Game.avalView(true);render();
    const ev=avalEv();if(!ev||ev.done||!avalOn()||!(myTicket&&myTicket.token))showMsg();avLast=0;
    clearInterval(iv);iv=setInterval(flush,1200);last=performance.now();requestAnimationFrame(draw);setTimeout(()=>{try{cv.focus({preventScroll:true})}catch(e){}},50)}
  function close(){open=false;root.hidden=true;document.body.classList.remove("rs-open");clearInterval(iv);flush()}
  document.addEventListener("visibilitychange",()=>{if(document.hidden&&open)flush()});
  window.addEventListener("pagehide",()=>{if(pend&&can()){try{const ev=avalEv();fetch("/api/coal",{method:"POST",keepalive:true,headers:{"content-type":"application/json","x-ticket-token":myTicket.token},body:JSON.stringify({nick:myTicket.nick,n:Math.min(pend,60),ev:ev.id})})}catch(e){}}});
  return{open:openA,close,isOpen:()=>open,render};
}
""".replace("__SNOWSVG__", SNOWSVG).replace("__SPK_ON__", SPK_ON).replace("__SPK_OFF__", SPK_OFF)
sub("let RO=null;\nfunction openRescue(){", AVJS + "let RO=null;\nfunction openRescue(){")

# po nástupu během laviny: připomenout zasypaný vagon / vrátit do panelu
sub("closeBoarding();renderHud();Game.setN(wagonCount());Game.refreshWagon();Game.flyTo(myTicket.wagon,0);toast(ONLINE?",
    "closeBoarding();renderHud();Game.setN(wagonCount());Game.refreshWagon();Game.flyTo(myTicket.wagon,0);if(avalOn()){if(AV_REOPEN){AV_REOPEN=false;setTimeout(openAval,2600)}else setTimeout(()=>toast(`Tvůj vagon № ${fmt(myTicket.wagon)} je pod lavinou. Klepni nahoře na Vyhrab vlak a pomoz ho vyhrabat!`),2900)}toast(ONLINE?")

# ---------------------------------------------------------------- správa
ADM = r"""function avalCardHtml(){
  if(!ONLINE)return "";
  const c=ADMIN_COAL||{};const ev=c.ev&&c.ev.kind==="avalanche"?c.ev:null;const st=c.stats;const act=!!ev&&!ev.done&&Date.now()<ev.end;
  const top=ev&&st&&st.top&&st.top.length?`<ol style="margin:6px 0 10px;padding-left:22px;font-size:.92rem">${st.top.map(([n,k],i)=>`<li>@${esc(n)} · <b>${fmt(k)}</b>${i<5?" ⛑️":""}</li>`).join("")}</ol>`:"";
  const prog=ev&&st?`<p style="font-size:1.05rem"><b>${fmt(st.total)}</b> / ${fmt(ev.goal)} lopat · ${fmt(st.players)} kopáčů${ev.done?" · <b style='color:var(--moss)'>vlak vyhrabán!</b>":""}</p>`:"";
  return `<div class="card"><h3>❄️ Lavina</h3>
    ${act?`<p class="muted" style="font-size:.9rem">Lavina běží od ${fmtDT(ev.start)}. Zasypané jsou vagóny od № ${fmt(ev.from)} do konce vlaku. Vlak stojí, dokud ho lidi nevyhrabou.</p>${prog}${top}
      <div class="row-f"><button class="btn" type="button" id="avRef">Obnovit</button><button class="btn small danger" type="button" id="avStop">Zrušit lavinu</button></div>`
    :`${ev?`${prog}${top}${ev.awarded?`<p class="fine">Odznak Horský záchranář: ${ev.awarded.map(n=>"@"+esc(n)).join(", ")||"nikdo"}</p>`:(ev.done&&st&&st.top&&st.top.length?`<div class="row-f"><button class="btn primary" type="button" id="avAward">Rozdat odznaky top 5</button></div>`:"")}`:""}
      <p class="fine">Lavina zasype vlak od zvoleného vagónu až do konce. Cestující na webu klepají a odhazují sníh lopatou (max. 3,5 lopaty za sekundu na člověka), vagóny se vyhrabávají popořadě. Vlak nepojede dál, dokud nebude cíl splněný. Top 5 kopáčů dostane odznak Horský záchranář, lyže a vlajku na vagón.</p>
      <div class="row-f"><div class="field"><label for="avG">Cíl (lopat)</label><input type="number" id="avG" min="10" step="10000" value="1000000"></div>
        <div class="field"><label for="avF">Zasypat od vagónu</label><input type="number" id="avF" min="1" value="6"></div></div>
      <div class="row-f"><button class="btn primary" type="button" id="avStart">Spustit lavinu</button></div>`}
    <div class="err" id="avErr"></div></div>`;
}
function rescueCardHtml(){"""
sub("function rescueCardHtml(){", ADM)
sub("S.heroes=ADMIN_COAL.heroes||[];S.coal=ADMIN_COAL.ev;renderAdmin();", "S.heroes=ADMIN_COAL.heroes||[];S.alpine=ADMIN_COAL.alpine||[];S.coal=ADMIN_COAL.ev;renderAdmin();")
sub("catch(e){if(e.status===401)return adminLogout();const er=$(\"#coErr\");if(er)er.textContent=e.message}};",
    "catch(e){if(e.status===401)return adminLogout();for(const id of [\"#coErr\",\"#rsErr\",\"#avErr\"]){const er=$(id);if(er)er.textContent=e.message}}};")
sub("""  if(b("rsStart"))b("rsStart").onclick=""", """  if(b("avStart"))b("avStart").onclick=()=>{const goal=+b("avG").value,from=+b("avF").value;if(!confirmInline(b("avStart"),"Opravdu spustit lavinu?"))return;call({action:"avalanche-start",goal,from},"Lavina zasypala vlak!")};
  if(b("avStop"))b("avStop").onclick=()=>{if(!confirmInline(b("avStop"),"Opravdu zrušit?"))return;call({action:"coal-stop"},"Lavina zrušena")};
  if(b("avAward"))b("avAward").onclick=()=>call({action:"coal-award",count:5},o=>`Horští záchranáři: ${o.winners.map(n=>"@"+n).join(", ")||"nikdo"}`);
  if(b("avRef"))b("avRef").onclick=async()=>{try{await adminLoad();renderAdmin()}catch(e){if(e.status===401)adminLogout()}};
  if(b("rsStart"))b("rsStart").onclick=""")
sub("    ${rescueCardHtml()}", "    ${avalCardHtml()}\n    ${rescueCardHtml()}")

# ---------------------------------------------------------------- 3D: materiály a sníh na vagónech
GEO = r"""
  /* ---------- LAVINA: závěje přes zasypané vagóny, valy podél vyhrabané trati ---------- */
  const snowMat=new THREE.MeshStandardMaterial({vertexColors:true,roughness:.9,metalness:0});
  function snowBlob(lx,h,rz,seed,sx=30,sy=10){const geo=new THREE.SphereGeometry(1,sx,sy,0,Math.PI*2,0,Math.PI/2);const P=geo.attributes.position,r=rng(seed);const ph=[r()*6,r()*6,r()*6,r()*6];
    for(let i=0;i<P.count;i++){let x=P.getX(i),y=P.getY(i),z=P.getZ(i);const n=.07*Math.sin(x*4.7+ph[0])*Math.cos(z*3.9+ph[1])+.05*Math.sin(x*9.3+z*6.1+ph[2])+.025*Math.sin(x*21+ph[3]);
      const k=y>.03?1+n:1;P.setXYZ(i,x*lx*k,y*h*(1+n*1.2),z*rz*k)}
    geo.computeVertexNormals();const Nn=geo.attributes.normal,col=[];for(let i=0;i<P.count;i++){const t=Math.max(0,Math.min(1,Nn.getY(i)*1.15));col.push(.72+.25*t,.8+.19*t,.91+.09*t)}
    geo.setAttribute("color",new THREE.Float32BufferAttribute(col,3));return geo}
  // závěj: dlouhý val přes celý vagón (plná výška až ke krajům, přesah do sousedů → souvislý hřbet)
  function snowRidge(H,R,seed){const Lx=STEP/2+2.6,geo=new THREE.PlaneGeometry(2*Lx,2*R,44,18);geo.rotateX(-Math.PI/2);const P=geo.attributes.position,r=rng(seed);const ph=[r()*6,r()*6,r()*6,r()*6,r()*6];
    for(let i=0;i<P.count;i++){const x=P.getX(i),zz=P.getZ(i);const u=Math.abs(zz)/R;const f=Math.pow(Math.max(0,1-u*u),.62);const ex=Math.max(0,(Math.abs(x)-STEP/2)/2.6);const gx=1-ex*ex*(3-2*ex);
      const n=.32*Math.sin(x*.55+ph[0])*Math.cos(zz*.7+ph[1])+.18*Math.sin(x*1.3+zz*.9+ph[2])+.08*Math.sin(x*3.1+ph[3])*Math.cos(zz*2.3+ph[4]);
      P.setY(i,Math.max(0,(H+n)*f*gx+(f>0?.05:0)))}
    geo.computeVertexNormals();const Nn=geo.attributes.normal,col=[];for(let i=0;i<P.count;i++){const t=Math.pow(Math.max(0,Math.min(1,Nn.getY(i))),1.6);col.push(.7+.27*t,.79+.2*t,.9+.1*t)}
    geo.setAttribute("color",new THREE.Float32BufferAttribute(col,3));return geo}
  const MOUND_GEOS=[snowRidge(6.3,5.5,11),snowRidge(6.6,5.8,23),snowRidge(6.1,5.4,37)];
  const BANK_GEOS=[snowBlob(STEP*.6,1.35,1.8,51,24,6),snowBlob(STEP*.58,1.6,1.6,67,24,6)];
  const snowWinMat=new THREE.MeshBasicMaterial({map:canvasTex(128,72,(g,w,h)=>{const gr=g.createLinearGradient(0,0,0,h);gr.addColorStop(0,"#cfe3f2");gr.addColorStop(1,"#f6fbff");g.fillStyle=gr;g.fillRect(0,0,w,h);
    g.fillStyle="rgba(150,185,215,.45)";for(let i=0;i<26;i++){g.beginPath();g.arc((i*37)%w,(i*23)%h,2+(i%4),0,7);g.fill()}g.fillStyle="rgba(255,255,255,.9)";g.beginPath();g.moveTo(0,h*.35);for(let x=0;x<=w;x+=8)g.lineTo(x,h*.3+Math.sin(x*.15)*5);g.lineTo(w,0);g.lineTo(0,0);g.fill()})});
  // odznak Horský záchranář: červený štít s bílou vločkou
  const alpMat=new THREE.MeshBasicMaterial({transparent:true,depthWrite:false,map:canvasTex(256,320,(g,w,h)=>{
    g.fillStyle="#b8231d";g.beginPath();g.moveTo(28,18);g.lineTo(228,18);g.lineTo(228,170);g.quadraticCurveTo(228,250,128,302);g.quadraticCurveTo(28,250,28,170);g.closePath();g.fill();
    g.strokeStyle="#fff";g.lineWidth=10;g.stroke();g.strokeStyle="#fff";g.lineWidth=11;g.lineCap="round";
    for(let i=0;i<3;i++){const a=i*Math.PI/3;g.beginPath();g.moveTo(128-Math.cos(a)*70,140-Math.sin(a)*70);g.lineTo(128+Math.cos(a)*70,140+Math.sin(a)*70);g.stroke()}
    g.lineWidth=8;for(let i=0;i<6;i++){const a=i*Math.PI/3,cx=128+Math.cos(a)*46,cy=140+Math.sin(a)*46;for(const d of [-.75,.75]){g.beginPath();g.moveTo(cx,cy);g.lineTo(cx+Math.cos(a+d)*20,cy+Math.sin(a+d)*20);g.stroke()}}
    g.fillStyle="#fff";g.font="900 27px 'Big Shoulders Display','Arial Black',sans-serif";g.textAlign="center";g.fillText("ZÁCHRANÁŘ",128,252)})});
  const flagMat=new THREE.MeshBasicMaterial({side:THREE.DoubleSide,map:canvasTex(128,80,(g,w,h)=>{g.fillStyle="#d13a1f";g.fillRect(0,0,w,h);g.fillStyle="#f2b233";g.fillRect(0,h-14,w,14);g.strokeStyle="#fff";g.lineWidth=5;g.lineCap="round";const cx=w/2,cy=h/2-6;
    for(let i=0;i<3;i++){const a=i*Math.PI/3;g.beginPath();g.moveTo(cx-Math.cos(a)*24,cy-Math.sin(a)*24);g.lineTo(cx+Math.cos(a)*24,cy+Math.sin(a)*24);g.stroke()}
    g.lineWidth=3.5;for(let i=0;i<6;i++){const a=i*Math.PI/3,x=cx+Math.cos(a)*15,y=cy+Math.sin(a)*15;for(const d of [-.8,.8]){g.beginPath();g.moveTo(x,y);g.lineTo(x+Math.cos(a+d)*7,y+Math.sin(a+d)*7);g.stroke()}}})});
  const skiMat=new THREE.MeshStandardMaterial({color:0xd8342b,roughness:.45,metalness:.1}),skiDark=new THREE.MeshStandardMaterial({color:0x1e2a33,roughness:.6});
"""
sub("  /* ---------- WAGON POOL ---------- */", GEO + "  /* ---------- WAGON POOL ---------- */")
sub("    for(let i=0;i<4;i++){const w=new THREE.Mesh(winGeo,nightWinMat);w.position.set(-WL/2+pw+.95+i*(pw+1.9),3.07,-1.37);g.add(w)}",
    "    s.backWins=[];s.bwSnow=false;for(let i=0;i<4;i++){const w=new THREE.Mesh(winGeo,nightWinMat);w.position.set(-WL/2+pw+.95+i*(pw+1.9),3.07,-1.37);g.add(w);s.backWins.push(w)}")
SLOT = r"""    s.snow=new THREE.Mesh(MOUND_GEOS[k%3],snowMat);s.snow.position.set(0,.02,-.3);if(k%2)s.snow.scale.x=-1;s.snow.visible=false;s.snow.receiveShadow=true;g.add(s.snow);
    s.bank=new THREE.Group();s.bank.visible=false;g.add(s.bank);for(const [z,i] of [[4.0,0],[-4.4,1]]){const b=new THREE.Mesh(BANK_GEOS[(k+i)%2],snowMat);b.position.set(0,.06,z);b.receiveShadow=true;s.bank.add(b)}
    s.alp=new THREE.Group();s.alp.visible=false;g.add(s.alp);
    for(const z of [-.42,.42]){s.alp.add(mesh(box(5.6,.07,.2),skiMat,1.4,4.97,z));const tip=mesh(box(.7,.07,.2),skiMat,4.45,5.1,z);tip.rotation.z=.42;s.alp.add(tip);s.alp.add(mesh(box(.5,.1,.24),skiDark,1.2,5.04,z))}
    s.alp.add(mesh(cyl(.05,.05,2.6,8),M(0xd9dde2),-3.6,6.1,0));s.alpFlag=new THREE.Mesh(new THREE.PlaneGeometry(1.5,.95),flagMat);s.alpFlag.geometry.translate(.75,0,0);s.alpFlag.position.set(-3.58,6.9,0);s.alp.add(s.alpFlag);
    s.alpPlate=mesh(new THREE.PlaneGeometry(1.0,1.25),alpMat,WL/2-2.6,1.92,1.515);s.alpPlate.visible=false;s.front.add(s.alpPlate);
    s.club=new THREE.Group();"""
sub("    s.club=new THREE.Group();", SLOT)
sub("    drawPlate(s,n,!!sp||gold||pw||bc||cl);const sgn=sp&&!pw?sp:\"\";s.sign.visible=!!sgn;if(sgn)drawSign(s,sgn);s.front.visible=true;\n  }",
    "    drawPlate(s,n,!!sp||gold||pw||bc||cl);const sgn=sp&&!pw?sp:\"\";s.sign.visible=!!sgn;if(sgn)drawSign(s,sgn);s.front.visible=true;\n    {let an=null;try{an=occupant(n).nick}catch{}const al=isAlpine(an);s.alp.visible=s.alpPlate.visible=al}\n    s.snowB=-1;\n  }")
sub('const gk=(Array.isArray(S.supporters)?S.supporters.join(","):"")+"|"+', 'const gk=(Array.isArray(S.supporters)?S.supporters.join(","):"")+"|"+(S.alpine||[]).join(",")+"|"+')

# ---------------------------------------------------------------- 3D: pole sněhu, sněžení, obláčky
SCENE = r"""
  // pole sněhu pod závějemi (textura drží na místě ve světě, posouvá se jen výřez kolem kamery)
  const fieldTex=canvasTex(512,256,(g,w,h)=>{const img=g.createImageData(w,h);const d=img.data;
    for(let y=0;y<h;y++)for(let x=0;x<w;x++){const u=x/w*Math.PI*2,v=y/h;const edge=.16+.05*Math.sin(u*3+1)+.035*Math.sin(u*7+2)+.02*Math.sin(u*17);const e2=.16+.05*Math.sin(u*2+4)+.04*Math.sin(u*5+1)+.02*Math.sin(u*13+3);
      const a=Math.max(0,Math.min(1,Math.min((v-edge*.55)/.06,(1-v-e2*.55)/.06)));const n=.5+.25*Math.sin(u*9+v*31)+.25*Math.sin(u*4-v*17);const i=(y*w+x)*4;
      d[i]=228+n*24;d[i+1]=238+n*16;d[i+2]=248+n*7;d[i+3]=a*255}g.putImageData(img,0,0)});
  fieldTex.wrapS=THREE.RepeatWrapping;
  const avField=new THREE.Mesh(new THREE.PlaneGeometry(1,70),new THREE.MeshStandardMaterial({map:fieldTex,transparent:true,roughness:.95,depthWrite:false}));avField.rotation.x=-Math.PI/2;avField.position.set(0,.07,-11);avField.visible=false;avField.receiveShadow=true;avField.renderOrder=1;scene.add(avField);
  const capTex=canvasTex(256,256,(g,w,h)=>{const img=g.createImageData(w,h);const d=img.data;for(let y=0;y<h;y++)for(let x=0;x<w;x++){const v=y/h,u=x/w;const edge=.6+.12*Math.sin(v*19)+.07*Math.sin(v*41+1)+.04*Math.sin(v*83);
      const ez=Math.min(v,1-v);const a=Math.max(0,Math.min(1,(edge-u)/.07))*Math.max(0,Math.min(1,(ez-.06-.03*Math.sin(u*9))/.06));const i=(y*w+x)*4;d[i]=236;d[i+1]=243;d[i+2]=250;d[i+3]=a*255}g.putImageData(img,0,0)});
  const avCap=new THREE.Mesh(new THREE.PlaneGeometry(26,70),new THREE.MeshStandardMaterial({map:capTex,transparent:true,roughness:.95,depthWrite:false}));avCap.rotation.x=-Math.PI/2;avCap.visible=false;avCap.renderOrder=1;scene.add(avCap);
  const FLN=480,flPos=new Float32Array(FLN*3),flV=new Float32Array(FLN);for(let i=0;i<FLN;i++){flPos[i*3]=(Math.random()-.5)*110;flPos[i*3+1]=Math.random()*34;flPos[i*3+2]=-28+Math.random()*70;flV[i]=1.1+Math.random()*1.6}
  const flGeo=new THREE.BufferGeometry();flGeo.setAttribute("position",new THREE.BufferAttribute(flPos,3));
  const flTex=canvasTex(32,32,g=>{const r=g.createRadialGradient(16,16,0,16,16,16);r.addColorStop(0,"rgba(255,255,255,1)");r.addColorStop(.5,"rgba(255,255,255,.6)");r.addColorStop(1,"rgba(255,255,255,0)");g.fillStyle=r;g.fillRect(0,0,32,32)});
  const flakes=new THREE.Points(flGeo,new THREE.PointsMaterial({map:flTex,size:.32,transparent:true,depthWrite:false,opacity:.9}));flakes.visible=false;flakes.frustumCulled=false;scene.add(flakes);
  const puffs=Array.from({length:18},()=>{const sp=new THREE.Sprite(new THREE.SpriteMaterial({map:smokeTex,transparent:true,depthWrite:false,opacity:0,color:0xffffff}));sp.visible=false;scene.add(sp);return{sp,t:9,vx:0,vy:0,vz:0}});
  const AVm={show:0,lastF:1e9,lastShown:-1,toast:false,seen:false,dirty:true,xFront:0,pi:0};let avalCam=false;
  const wxf=f=>{const a=Math.floor(f);return wagonX(a)+(wagonX(a+1)-wagonX(a))*(f-a)};
"""
sub("  /* ---------- WAGON POOL ---------- */", SCENE + "  /* ---------- WAGON POOL ---------- */")

# kamera: dotyk / let / skok ruší pohled na lavinu
sub('canvas.addEventListener("pointerdown",e=>{rescueCam=false;', 'canvas.addEventListener("pointerdown",e=>{rescueCam=false;avalCam=false;')
sub("function flyTo(n,zEnd=0){rescueCam=false;", "function flyTo(n,zEnd=0){rescueCam=false;avalCam=false;")
sub("jump(n,zv){fly=null;vx=0;rescueCam=false;", "jump(n,zv){fly=null;vx=0;rescueCam=false;avalCam=false;")
sub("    rescueView(v){", """    avalView(v){avalCam=!!v;if(v){fly=null;vx=0;z=tz=.9}},
    rescueView(v){""")

# každý snímek: zastavení vlaku, stav sněhu, kamera, schování stromů pod sněhem
FRAME1 = r"""    {const on=avalOn(),e=avalEv();if(on){speed=0;tspeed=0;if(!AVm.seen){AVm.seen=true;avalCam=true;z=tz=.9}}
     const tgt=on?1:0,prev=AVm.show;AVm.show+=(tgt-AVm.show)*Math.min(1,dt*(on?2.2:(e&&e.done?.5:2.5)));if(!on&&AVm.show<.004)AVm.show=0;if(on&&AVm.show>.996)AVm.show=1;
     if((prev>0)!==(AVm.show>0)){AVm.dirty=true;scLast.f=0}
     if(on){const F=avalF();if(Math.abs(F-AVm.lastF)>.002){AVm.lastF=F;AVm.dirty=true}AVm.xFront=wxf(F-.5)}
     if(avalCam&&AVm.show>0){fly=null;cx=tx=clampX(AVm.xFront-4);z=tz=.9}}
"""
sub("    speed+=(tspeed-speed)*Math.min(1,dt*.8);if(!reduce)travel+=dt*11*speed;", FRAME1 + "    speed+=(tspeed-speed)*Math.min(1,dt*.8);if(!reduce)travel+=dt*11*speed;")

FRAME2 = r"""
    {const sh=AVm.show,e=avalEv();
     if(sh>0&&e){const {from}=avalRange();const F=AVm.lastF;const foc=z<.5?focusN:-1;
       for(const s of slots){if(!s.g.visible||s.n<from){if(s.snow.visible){s.snow.visible=false;s.bank.visible=false}if(s.bwSnow){s.bwSnow=false;s.backWins.forEach(w=>w.material=nightWinMat)}continue}
         const b=Math.max(0,Math.min(1,s.n-F+1))*sh;s.snow.visible=b>.01&&s.n!==foc;s.snow.scale.y=Math.max(.01,b);s.bank.visible=true;s.bank.scale.y=Math.max(.01,sh);
         const bw=b>.35;if(bw!==s.bwSnow){s.bwSnow=bw;s.backWins.forEach(w=>w.material=bw?snowWinMat:nightWinMat)}}
       const xHead=wagonX(from)+WL/2+GAP/2,xTail=wagonX(N)-WL/2-30,L0=cx-900,R0=cx+900,a=Math.max(xTail,L0),b2=Math.min(xHead,R0);
       if(b2>a){avField.visible=true;avField.scale.x=b2-a;avField.position.x=(a+b2)/2;fieldTex.repeat.x=(b2-a)/60;fieldTex.offset.x=a/60;avField.material.opacity=sh}else avField.visible=false;
       avCap.visible=Math.abs(xHead-cx)<900;avCap.position.set(xHead+13-.5,.075,-11);avCap.material.opacity=sh;
       if(!reduce){flakes.visible=true;flakes.material.opacity=.9*sh;const P=flakes.geometry.attributes.position.array,tt=now/1000,ox=pose.l[0];
         for(let i=0;i<FLN;i++){let y=P[i*3+1]-flV[i]*dt;if(y<0)y+=34;P[i*3+1]=y;let x=P[i*3]+Math.sin(tt*.7+i)*dt*.6-ox;x=((x+55)%110+110)%110-55;P[i*3]=x+ox}flakes.geometry.attributes.position.needsUpdate=true}else flakes.visible=false;
       // obláčky sněhu tam, kde se kope
       if(on2()){const gain=AVm.lastShown<0?0:Math.max(0,AVS.shown-AVm.lastShown);AVm.lastShown=AVS.shown;let k=Math.min(4,Math.ceil(gain));while(k-->0){const p=puffs[AVm.pi++%puffs.length];p.t=0;p.sp.visible=true;p.sp.position.set(AVm.xFront+(Math.random()-.5)*3,3.5+Math.random()*2.5,1.5+Math.random()*2.5);p.vx=(Math.random()-.3)*3;p.vy=2.5+Math.random()*2;p.vz=1.5+Math.random()*2}}
       for(const p of puffs){if(p.t>1.2){if(p.sp.visible)p.sp.visible=false;continue}p.t+=dt;p.sp.position.x+=p.vx*dt;p.sp.position.y+=p.vy*dt;p.sp.position.z+=p.vz*dt;p.vy-=3*dt;p.sp.scale.setScalar(1.6+p.t*3.4);p.sp.material.opacity=.85*(1-p.t/1.2)}
       if(foc>0&&avalBuried(foc)>.3&&!AVm.toast){AVm.toast=true;toast(myTicket&&+myTicket.wagon===foc?"Tvůj vagon je pod lavinou! Klepni nahoře na Vyhrab vlak a pomoz ho vyhrabat.":"Tenhle vagon je zasypaný lavinou. Pomoz ho vyhrabat!")}
       for(const s of slots)if(s.alp.visible&&s.g.visible&&!reduce){s.alpFlag.rotation.y=Math.sin(now/300+s.n)*.3;s.alpFlag.scale.x=1-Math.abs(Math.sin(now/340+s.n))*.1}}
     else if(AVm.dirty||avField.visible||flakes.visible){avField.visible=avCap.visible=flakes.visible=false;for(const p of puffs)p.sp.visible=false;for(const s of slots){s.snow.visible=s.bank.visible=false;if(s.bwSnow){s.bwSnow=false;s.backWins.forEach(w=>w.material=nightWinMat)}}AVm.lastShown=-1;AVm.dirty=false}
     if(sh===0&&!reduce)for(const s of slots)if(s.alp.visible&&s.g.visible){s.alpFlag.rotation.y=Math.sin(now/300+s.n)*.3;s.alpFlag.scale.x=1-Math.abs(Math.sin(now/340+s.n))*.1}}
"""
FRAME2 = FRAME2.replace("on2()", "avalOn()")
sub("    const pose=camPose(cx,z);camera.position.set(pose.p[0]+TSH,pose.p[1],pose.p[2]);camera.lookAt(pose.l[0]+TSH,pose.l[1],pose.l[2]);",
    "    const pose=camPose(cx,z);camera.position.set(pose.p[0]+TSH,pose.p[1],pose.p[2]);camera.lookAt(pose.l[0]+TSH,pose.l[1],pose.l[2]);" + FRAME2 +
    "    if(avalCam&&AVm.show>0){const t2=now/1000,op=typeof AO!=='undefined'&&AO&&AO.isOpen(),xf=AVm.xFront;camera.position.set(xf+20+Math.sin(t2*.18)*2.5,op?25:16,op?42:42);camera.lookAt(xf-8,op?-10:0,-2)}\n")

HIDE = r"""    if(AVm.show>0&&(scDirty||AVm.dirty)){const {from}=avalRange();const xa=wagonX(N)-WL/2-40,xb=wagonX(from)+WL/2+GAP/2+18;const mm=new THREE.Matrix4();
      const hz=(im,n)=>{for(let i=0;i<n;i++){im.getMatrixAt(i,mm);const x=mm.elements[12],zz=mm.elements[14];if(x>xa&&x<xb&&zz>-50&&zz<26){mm.makeScale(0,0,0);im.setMatrixAt(i,mm)}}im.instanceMatrix.needsUpdate=true};
      hz(trees,TR);hz(bushes,BU);hz(houses,HO);hz(roofs,HO);hz(fields,FI);AVm.dirty=false}
"""
sub("    if(gorgeOn&&(scDirty||gorgeDirty)){", HIDE + "    if(gorgeOn&&(scDirty||gorgeDirty)){")

open(P, "w").write(s)
print("OK", len(s))

s = open(P).read()
def sub2(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
sub2('$("#bLook").onclick=()=>{closeBoarding();Game.flyTo(Math.min(6,wagonCount()),.75)};','$("#bLook").onclick=()=>{closeBoarding();if(avalOn()&&Game.avalView)Game.avalView(true);else Game.flyTo(Math.min(6,wagonCount()),.75)};')
open(P,"w").write(s)
print("OK2")
