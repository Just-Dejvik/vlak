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
SEG=[(0,3.04,"Tenhle člověk napsal Třebíč dvacet šestkrát"),(3.39,4.76,"A má z toho jeden hlas"),(5.16,8.0,"Další napsal osmdesát osmkrát Vimperk"),(8.33,8.94,"Taky jeden"),(9.28,10.74,"Santa totiž počítá lidi"),(11.0,11.93,"ne komentáře"),(12.30,13.51,"A zatím jede do Prahy"),(13.83,16.17,"Jestli ho chceš u vás nepiš to stokrát"),(16.40,17.24,"Sežeň sousedy"),(17.56,19.50,"Hlasuje se jenom do dneška do večera")]
v,_=librosa.load("/home/claude/vlak/video/voice37.wav",sr=16000);H=160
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
json.dump(out,open("/home/claude/vlak/video/r37/words.json","w"),ensure_ascii=False)
print(out)
