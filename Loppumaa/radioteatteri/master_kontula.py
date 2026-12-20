import json
import re
import subprocess
from pathlib import Path
out=Path("valmiit")
def run(args):
    subprocess.run(args,check=True)
raw=out/"kontula_master_raw.wav"
args=["ffmpeg","-y","-i",str(out/"odessa_tunnus.mp3"),"-i",str(out/"kontula_casting.wav"),"-stream_loop","-1","-i",str(out/"kontula_pub.wav")]
music=Path("musiikki/BeerDelight.mp3")
graph="[0:a]aresample=48000,aformat=channel_layouts=stereo,apad=pad_dur=1[intro];[1:a]aresample=48000,aformat=channel_layouts=stereo[v];[2:a]aresample=48000,pan=stereo|c0=c0|c1=0.8*c0,adelay=0|17,volume=0.55[b];"
if music.is_file():
    args+=["-stream_loop","-1","-i",str(music)]
    graph+="[3:a]aresample=48000,aformat=channel_layouts=stereo,volume=0.045[m];[v][b][m]amix=inputs=3:duration=first:normalize=0[p];"
else:
    graph+="[v][b]amix=inputs=2:duration=first:normalize=0[p];"
graph+="[intro][p]concat=n=2:v=0:a=1[a]"
run(args+["-filter_complex",graph,"-map","[a]","-c:a","pcm_f32le",str(raw)])
base="loudnorm=I=-16:TP=-1.5:LRA=11"
p=subprocess.run(["ffmpeg","-hide_banner","-i",str(raw),"-af",base+":print_format=json","-f","null","-"],capture_output=True,text=True,check=True)
m=json.loads(re.findall(r"\{[^{}]+\}",p.stderr)[-1])
f=base+f":measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true:print_format=json"
wav=out/"Odessa_Kontula_FINAL.wav"
run(["ffmpeg","-y","-i",str(raw),"-af",f,"-ar","48000","-ac","2","-c:a","pcm_s24le",str(wav)])
mp3=wav.with_suffix(".mp3")
run(["ffmpeg","-y","-i",str(wav),"-b:a","320k","-metadata","title=Kontulan tapahtumista alkaa","-metadata","artist=Radioteaterski à Odessa",str(mp3)])
report={"music_included":music.is_file(),"target_lufs":-16,"target_dbtp":-1.5,"files":{}}
for file in (wav,mp3):
    p=subprocess.run(["ffmpeg","-hide_banner","-i",str(file),"-af",base+":print_format=json","-f","null","-"],capture_output=True,text=True,check=True)
    report["files"][file.name]=json.loads(re.findall(r"\{[^{}]+\}",p.stderr)[-1])
(out/"master_report.json").write_text(json.dumps(report,indent=2))
raw.unlink()
