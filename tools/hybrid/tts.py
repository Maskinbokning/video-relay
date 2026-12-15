import soundfile as sf, subprocess
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/kokoro/kokoro-v1.0.onnx','/home/claude/kokoro/voices-v1.0.bin')
G="asetrate=24000*0.93,aresample=24000,atempo=1.075,vibrato=f=5.5:d=0.12,highpass=f=120"
S="asetrate=24000*1.04,aresample=24000,atempo=0.96"
lines=[("g1","Let me see that.","bf_emma",0.9,G),
("g2","Two hundred and twelve? You're not sick. You're boiling water!","bf_emma",0.92,G),
("s1","So... no school?","am_puck",0.95,S)]
for n,t,v,sp,f in lines:
    a,sr=k.create(t,voice=v,speed=sp,lang='en-us' if v.startswith('a') else 'en-gb')
    sf.write(n+'_raw.wav',a,sr)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',n+'_raw.wav','-af',f,'-ar','48000',n+'.wav'])
    print(n, len(a)/sr)
