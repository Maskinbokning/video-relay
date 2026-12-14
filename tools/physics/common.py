import numpy as np, cairo, subprocess, colorsys, math
W,H,FPS,SR=1080,1920,30,44100
# Hall of the Mountain King (Grieg 1875, public domain) MIDI notes
MELODY=[59,61,62,64,66,62,66, 65,61,65, 64,60,64, 59,61,62,64,66,62,66,71,69,66,62,66,69]
def midi_hz(m): return 440*2**((m-69)/12)
def pluck(freq,dur=0.35,vol=0.5):
    t=np.arange(int(SR*dur))/SR
    env=np.exp(-t*9)*np.minimum(1,t*400)
    s=(np.sin(2*np.pi*freq*t)+0.35*np.sin(2*np.pi*2*freq*t)*np.exp(-t*6)+0.15*np.sin(2*np.pi*3*freq*t)*np.exp(-t*12))
    return (s*env*vol).astype(np.float32)
def mix(events,total):
    a=np.zeros(int(SR*total)+SR,np.float32)
    for t,snd in events:
        i=int(t*SR); n=min(len(snd),len(a)-i)
        if n>0: a[i:i+n]+=snd[:n]
    # soft limiter
    a=np.tanh(a*1.2)*0.85
    return a[:int(SR*total)]
def write_wav(a,path):
    import wave
    b=(np.clip(a,-1,1)*32767).astype(np.int16)
    st=np.repeat(b[:,None],2,1)
    with wave.open(path,'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes())
def hsv(h,s=0.85,v=1.0): return colorsys.hsv_to_rgb(h%1,s,v)
class Enc:
    def __init__(self,path):
        self.p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',path],stdin=subprocess.PIPE)
        self.surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H)
    def ctx(self): return cairo.Context(self.surf)
    def push(self): self.surf.flush(); self.p.stdin.write(bytes(self.surf.get_data()))
    def close(self): self.p.stdin.close(); self.p.wait()
def text(c,s,x,y,size,rgb=(1,1,1),stroke=0,anchor='c',font='Poppins'):
    c.select_font_face(font,cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    e=c.text_extents(s); tx=x-e.width/2-e.x_bearing if anchor=='c' else x
    c.move_to(tx,y); c.text_path(s)
    if stroke: c.set_source_rgb(0,0,0); c.set_line_width(stroke); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve()
    c.set_source_rgb(*rgb); c.fill()
def mux(v,a,out):
    subprocess.run(['ffmpeg','-v','error','-y','-i',v,'-i',a,'-c:v','copy','-c:a','aac','-b:a','192k','-shortest',out],check=True)
