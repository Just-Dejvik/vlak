#!/usr/bin/env bash
# Přenese aktuální web do video/_site a zpřístupní objekty pro kameru a řízení rychlosti vlaku.
cd "$(dirname "$0")/.." && python3 - <<'PY'
s=open('index.html').read()
def R(a,b):
    global s
    assert s.count(a)>=1,a[:60]; s=s.replace(a,b,1)
R("  return{ok:true,","  window.__R=renderer;window.__LOCO=loco;window.__G={avatarSlot,petSlot,interior,camera,scene,slots,loco,lounge,XM,buildAvatar,driverSlot,extrasSlot,lmFar,lmNear,stationSign,goldMat,goldRoofMat};\n  return{ok:true,")
b="    const pose=camPose(cx,z);camera.position.set(pose.p[0]+TSH,pose.p[1],pose.p[2]);camera.lookAt(pose.l[0]+TSH,pose.l[1],pose.l[2]);"
R(b,b+"if(window.__camOv)window.__camOv(camera,dt,travel);")
R("if(!reduce)travel+=dt*11*speed;","if(window.__spd!=null)speed=tspeed=window.__spd;if(!reduce)travel+=dt*11*speed;")
R('renderer.render(ovScene,ovCam);','if(window.__ovc)window.__ovc(ovCam,ovScene,ovP,ovN*STEP+11,ovN,STEP);renderer.render(ovScene,ovCam);')
R('until:"2026-12-27T00:00:00+01:00"','until:"2020-01-01T00:00:00+01:00"') # XMAS_STOP: ve filmu si zastávku řídí scéna
open('video/_site/index.html','w').write(s)
PY
