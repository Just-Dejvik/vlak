import ctypes, numpy as np, espeakng_loader, librosa, json, sys
lib=ctypes.CDLL(espeakng_loader.get_library_path())
class Ev(ctypes.Structure):
    class U(ctypes.Union): _fields_=[("number",ctypes.c_int),("name",ctypes.c_char_p),("string",ctypes.c_char*8)]
    _fields_=[("type",ctypes.c_int),("uid",ctypes.c_uint),("text_position",ctypes.c_int),("length",ctypes.c_int),("audio_position",ctypes.c_int),("sample",ctypes.c_int),("user_data",ctypes.c_void_p),("id",U)]
buf=[];evs=[]
CB=ctypes.CFUNCTYPE(ctypes.c_int,ctypes.POINTER(ctypes.c_short),ctypes.c_int,ctypes.POINTER(Ev))
def cb(w,n,e):
    if w and n>0: buf.append(np.ctypeslib.as_array(w,(n,)).copy())
    i=0
    while e[i].type!=0:
        if e[i].type==1: evs.append((e[i].text_position,e[i].audio_position/1000))
        i+=1
    return 0
c=CB(cb)
sr=lib.espeak_Initialize(2,200,espeakng_loader.get_data_path().encode(),0);lib.espeak_SetSynthCallback(c)
print("sr",sr,"voice",lib.espeak_SetVoiceByName(b"cs"));lib.espeak_SetParameter(1,170,0)
def synth(t):
    buf.clear();evs.clear();b=t.encode()
    lib.espeak_Synth(b,ctypes.c_size_t(len(b)+1),0,1,0,1,None,None);lib.espeak_Synchronize()
    return np.concatenate(buf).astype(float)/32768,[x[1] for x in evs]
SEG=[(0,2.57,"Tenhle vlak řídí cizí lidi z internetu"),(3.02,4.91,"Každej vagon je jeden člověk"),(5.27,6.89,"A už jich je přes tři tisíce"),(7.31,10.29,"O Vánocích vybírali jedno město kde zastaví Santa"),(10.68,12.74,"Praha porazila Brno o dva hlasy"),(13.02,15.11,"A Hrádek u Rokycan porazil Plzeň"),(15.48,17.09,"Na Silvestra zastavíme znova"),(17.41,19.04,"A Praha už hrát nesmí"),(19.40,20.39,"Napiš svoje město"),(20.75,21.55,"Jeden člověk"),(21.80,22.68,"jeden hlas")]
v,_=librosa.load("/home/claude/vlak/video/voice38.wav",sr=16000);H=160
def feat(x):
    m=librosa.feature.mfcc(y=x,sr=16000,n_mfcc=13,hop_length=H,n_fft=512);m=(m-m.mean(1,keepdims=True))/(m.std(1,keepdims=True)+1e-6);d=librosa.feature.delta(m);return np.vstack([m[1:],d[1:]*.5,m[:1]*.7])
out=[]
for a,b,t in SEG:
    x,ev=synth(t);x=librosa.resample(x,orig_sr=sr,target_sr=16000);y0=np.nonzero(np.abs(x)>.01)[0];s0,s1=y0[0],y0[-1];x=x[s0:s1]
    D,wp=librosa.sequence.dtw(feat(x),feat(v[int(a*16000):int(b*16000)]),metric="cosine",step_sizes_sigma=np.array([[1,1],[1,2],[2,1]]) )if False else librosa.sequence.dtw(feat(x),feat(v[int(a*16000):int(b*16000)]),metric="cosine")
    wp=wp[::-1];W=t.split();ev=ev[:len(W)]
    if len(ev)!=len(W):print("MISMATCH",len(ev),len(W),t)
    for w,e in zip(W,ev):
        f=max(0,(e-s0/16000))*100;j=np.median([q for p,q in wp if abs(p-f)<=1] or [0]);out.append((round(a+j/100,2),w))
json.dump(out,open("/home/claude/vlak/video/r38/words.json","w"),ensure_ascii=False)
print(out)
