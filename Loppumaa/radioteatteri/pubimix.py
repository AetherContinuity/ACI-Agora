import array, math, random, wave, subprocess
from pathlib import Path
out=Path("valmiit")
rate=22050
rng=random.Random(98)
samples=array.array("h")
for i in range(rate*24):
    t=i/rate
    y=.012*rng.uniform(-1,1)
    for j,f in enumerate((119,147,183,217,261)):
        y+=.012*(.5+.5*math.sin(2*math.pi*(.3+j*.07)*t))*math.sin(2*math.pi*f*t+3*math.sin(t*(1.3+j*.2)))
    for onset in (2.1,8.4,17.2):
        d=t-onset
        if 0<=d<.8:
            y+=.07*math.exp(-8*d)*(math.sin(2*math.pi*1830*d)+.4*math.sin(2*math.pi*2710*d))
    y*=min(1,t/.3,(24-t)/.3)
    samples.append(int(32767*y))
with wave.open(str(out/"kontula_pub.wav"),"wb") as w:
    w.setparams((1,2,rate,0,"NONE","not compressed"))
    w.writeframes(samples.tobytes())
args=["ffmpeg","-y","-i",str(out/"kontula_casting.wav"),"-stream_loop","-1","-i",str(out/"kontula_pub.wav")]
music=Path("musiikki/BeerDelight.mp3")
if music.is_file():
    args+=["-stream_loop","-1","-i",str(music)]
    filters="[1:a]volume=0.55[b];[2:a]volume=0.045[m];[0:a][b][m]amix=inputs=3:duration=first:normalize=0"
else:
    filters="[1:a]volume=0.55[b];[0:a][b]amix=inputs=2:duration=first:normalize=0"
subprocess.run(args+["-filter_complex",filters+",loudnorm=I=-16:TP=-1.5:LRA=11","-ar","44100","-ac","1",str(out/"kontula_pubmix.wav")],check=True)
