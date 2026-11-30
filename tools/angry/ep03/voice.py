import numpy as np, wave, json
SR=44100; DUR=13.4
LINES=[("really",1.2,"Oh... really?"),("not",4.3,"Ha! Not today."),("stop",7.05,"STOP DRIPPING ON ME!"),("never",8.85,"Never mind."),("missed",10.3,"Ha. Missed me.")]
GAIN={"stop":1.6}
def load(p):
    w=wave.open(p); return np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float32)/32768
tot=np.zeros(int(DUR*SR)); segs=[]
for k,t0,txt in LINES:
    a=load(f"v_{k}.wav")*GAIN.get(k,1.0); a=np.tanh(a*1.5)/1.2 if k=="stop" else a
    s=int(t0*SR); e=min(len(tot),s+len(a)); tot[s:e]+=a[:e-s]; segs.append((k,t0,t0+len(a)/SR,txt))
tot/=np.abs(tot).max(); tot*=0.95
np.save("voice.npy",tot)
env=[float(np.sqrt(np.mean(tot[int(i/30*SR):int((i+1)/30*SR)]**2))) for i in range(int(DUR*30))]
json.dump(dict(segs=segs,env=env),open("voice.json","w")); print(segs)
