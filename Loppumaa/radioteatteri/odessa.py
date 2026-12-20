import math
import random
import wave
import array
import subprocess
from pathlib import Path

rate = 44100
rng = random.Random(42)
out = Path("valmiit")
out.mkdir(exist_ok=True)
bed = array.array("h")
for i in range(rate * 12):
    t = i / rate
    y = 0.008 * rng.uniform(-1, 1)
    if t < 2.8:
        e = min(1, t / .35, (2.8-t)/.5)
        y += .19 * e * (math.sin(2*math.pi*110*t)+.3*math.sin(2*math.pi*220*t))
    for onset in (2.8, 3.12, 3.65):
        d = t-onset
        if 0 <= d < 1:
            y += .09 * math.exp(-7*d) * (math.sin(2*math.pi*1850*d)+.4*math.sin(2*math.pi*2730*d))
    if 3.8 <= t < 11.8:
        d = t-3.8
        notes = (220, 261.63, 293.66, 246.94, 220, 196, 220, 220)
        f = notes[min(7,int(d))]
        env = min(1,(d%1)/.08,(1-d%1)/.12)
        y += .045 * env * (1+.15*math.sin(2*math.pi*5*t))*sum(math.sin(2*math.pi*f*k*t)/k for k in range(1,5))
    bed.append(int(max(-1,min(1,y))*32767))
with wave.open(str(out/"odessa_bed.wav"),"wb") as w:
    w.setparams((1,2,rate,0,"NONE","not compressed"))
    w.writeframes(bed.tobytes())
subprocess.run(["piper","--model","models/fi_FI-harri-medium.onnx","--output_file",str(out/"odessa_voice.wav")],input="Radioteaterski à Odessa. Radio Loppumaan kansainvälinen kuunnelmaosasto.".encode(),check=True)
subprocess.run(["ffmpeg","-y","-i",str(out/"odessa_bed.wav"),"-i",str(out/"odessa_voice.wav"),"-filter_complex","[1:a]adelay=4200,volume=1.1[v];[0:a][v]amix=inputs=2:duration=longest:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11","-b:a","192k",str(out/"odessa_tunnus.mp3")],check=True)
