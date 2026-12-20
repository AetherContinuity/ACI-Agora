"""Synthetic soundscape demo; no external recordings."""
import subprocess
from pathlib import Path
import math, random, wave, array

root = Path(__file__).resolve().parent
out = root / "valmiit"
out.mkdir(exist_ok=True)
rate = 22050
rng = random.Random(98)
def sound(name, seconds, fn):
    p = out / (name + ".wav")
    samples = array.array("h")
    for i in range(int(seconds * rate)):
        t = i / rate
        fade = min(1, t / .15, (seconds-t)/.15)
        samples.append(int(32767 * max(-1,min(1,fn(t)*fade))))
    with wave.open(str(p),"wb") as w:
        w.setparams((1,2,rate,0,"NONE","not compressed"))
        w.writeframes(samples.tobytes())
    return p
hall = sound("halli",4,lambda t: .13*math.sin(2*math.pi*50*t)+.06*math.sin(2*math.pi*100*t)+.025*rng.uniform(-1,1))
glass = sound("lasi",1.4,lambda t: .25*math.exp(-5*t)*(math.sin(2*math.pi*1800*t)+.4*math.sin(2*math.pi*2700*t)))
machine = sound("stoolberg",5,lambda t: .13*math.sin(2*math.pi*(35*t+5*t*t))+.05*math.sin(2*math.pi*100*t)+sum(.22*math.exp(-90*(t-a))*rng.uniform(-1,1) for a in (.3,.7,1.1) if t>=a))
# Synthetic room noise, not actual human conversation.
room = sound("pubi",12,lambda t: .045*rng.uniform(-1,1)+sum(.009*math.sin(2*math.pi*f*t+math.sin(t*1.7+j)) for j,f in enumerate((130,173,211,247,310))))
speech = out / "pilotti_001.wav"
subprocess.run(["ffmpeg","-y","-i",str(hall),"-i",str(speech),"-stream_loop","-1","-i",str(room),"-i",str(glass),"-i",str(machine),"-filter_complex","[1:a]aformat=sample_rates=44100:channel_layouts=mono[v];[2:a]volume=0.25,aformat=sample_rates=44100:channel_layouts=mono[b];[3:a]volume=0.4,adelay=1800,aformat=sample_rates=44100:channel_layouts=mono[g];[v][b][g]amix=inputs=3:duration=first:normalize=0[p];[0:a]aformat=sample_rates=44100:channel_layouts=mono[h];[4:a]aformat=sample_rates=44100:channel_layouts=mono[m];[h][p][m]concat=n=3:v=0:a=1,loudnorm=I=-16:TP=-1.5:LRA=11[a]","-map","[a]","-ar","44100","-b:a","128k",str(out/"pilotti_001_miksaus.mp3")],check=True)
