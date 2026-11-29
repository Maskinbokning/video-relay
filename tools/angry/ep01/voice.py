import numpy as np, wave, subprocess, json
SR=44100
LINES=[("ww",1.85,"Wait... WHAT?"),("come",5.0,"Come on. Don't do this to me."),("calm",9.9,"Stay calm... stay calm..."),("serious",13.5,"ARE YOU SERIOUS?!"),("never",20.95,"Never mind.")]
def load(p):
    w=wave.open(p); a=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float32)/32768; return a
tot=np.zeros(int(25*SR)); segs=[]
for k,t0,txt in LINES:
    a=load(f"v_{k}.wav"); s=int(t0*SR); tot[s:s+len(a)]+=a; segs.append((k,t0,t0+len(a)/SR,txt))
tot/=max(1e-6,np.abs(tot).max()); tot*=0.95
np.save("voice.npy",tot)
w=wave.open("voice.wav","wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((tot*32767).astype(np.int16).tobytes()); w.close()
env=[float(np.sqrt(np.mean(tot[int(i/30*SR):int((i+1)/30*SR)]**2))) for i in range(25*30)]
json.dump(dict(segs=segs,env=env),open("voice.json","w"))
print(segs)
