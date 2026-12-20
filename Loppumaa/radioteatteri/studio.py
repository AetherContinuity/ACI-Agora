import argparse
import json
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def run(args, **kwargs):
    subprocess.run(args, check=True, **kwargs)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("episode")
    args = parser.parse_args()
    if not args.episode.isidentifier():
        parser.error("Virheellinen jakson nimi")
    for exe in ("piper", "ffmpeg"):
        if not shutil.which(exe):
            parser.error(f"Puuttuva ohjelma: {exe}")
    voices = json.loads((ROOT / "aanet.json").read_text(encoding="utf-8"))
    lines = json.loads((ROOT / "kasikirjoitukset" / (args.episode + ".json")).read_text(encoding="utf-8"))
    tracks = ROOT / "puheraidat" / args.episode
    tracks.mkdir(parents=True, exist_ok=True)
    output = ROOT / "valmiit"
    output.mkdir(exist_ok=True)
    clips = []
    for i, line in enumerate(lines):
        voice = voices[line["role"]]
        model = ROOT / voice["model"]
        if not model.is_file() or not Path(str(model) + ".json").is_file():
            raise SystemExit(f"Puuttuva malli tai asetustiedosto: {model}")
        raw = tracks / f"{i:04d}_raw.wav"
        clip = tracks / f"{i:04d}.wav"
        run(["piper", "--model", str(model), "--output_file", str(raw), "--length_scale", str(voice["length_scale"])], input=line["text"].encode("utf-8"))
        pause = float(line.get("pause", 450)) / 1000
        run(["ffmpeg", "-y", "-i", str(raw), "-af", f"apad=pad_dur={pause}", "-ar", "44100", "-ac", "1", "-c:a", "pcm_s16le", str(clip)])
        clips.append(clip.name)
    manifest = tracks / "concat.txt"
    manifest.write_text("".join(f"file '{name}'\n" for name in clips), encoding="utf-8")
    wav = output / (args.episode + ".wav")
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "1", "-i", str(manifest), "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", "44100", str(wav)])
    run(["ffmpeg", "-y", "-i", str(wav), "-c:a", "libmp3lame", "-b:a", "128k", str(wav.with_suffix(".mp3"))])

if __name__ == "__main__":
    main()
