"""Create narration MP3s from content/*.txt. Needs internet.

Existing files are kept, so your own recordings are safe.
Use --force to regenerate everything (this overwrites recordings).
"""
import sys
from pathlib import Path

from gtts import gTTS

ROOT = Path(__file__).resolve().parent
(ROOT / "audio").mkdir(exist_ok=True)

for text_file in sorted((ROOT / "content").glob("*.txt")):
    target = ROOT / "audio" / f"{text_file.stem}.mp3"
    if target.exists() and "--force" not in sys.argv:
        continue
    text = text_file.read_text(encoding="utf-8").strip()
    partial = target.with_suffix(".part")
    gTTS(text, lang="bn").save(str(partial))
    partial.replace(target)  # no half-written MP3 if the download fails
    print("created", target.name)
