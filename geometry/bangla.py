"""Draws Bangla text as images, because Tk misplaces vowel signs and conjuncts."""
import shutil
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageTk, features


def _find_font():
    windows = Path("C:/Windows/Fonts/Nirmala.ttc")
    candidates = [str(windows)] if windows.exists() else [str(Path("C:/Windows/Fonts/Nirmala.ttf"))]
    if shutil.which("fc-match"):
        candidates.insert(0, subprocess.run(
            ["fc-match", "-f", "%{file}", "Noto Sans Bengali:lang=bn"],
            capture_output=True, text=True).stdout)
    for path in candidates:
        if path and Path(path).exists():
            return path
    raise SystemExit("No Bangla font found. Install one, e.g. sudo apt install fonts-noto-core")


if not features.check("raqm"):
    raise SystemExit("Bangla shaping is unavailable. Install FriBiDi: sudo apt install libfribidi0")

FONT = ImageFont.truetype(_find_font(), 20, layout_engine=ImageFont.Layout.RAQM)


def _wrap(text, width):
    lines = [""]
    for word in text.split():
        trial = f"{lines[-1]} {word}".strip()
        if lines[-1] and FONT.getlength(trial, language="bn") > width:
            lines.append(word)
        else:
            lines[-1] = trial
    return "\n".join(lines)


def set_text(widget, text, colour="black", width=None):
    """Show text on a Button or Label as a picture."""
    if not text:
        widget.config(image="")
        widget.picture = None
        return
    if width:
        text = _wrap(text, width)
    options = dict(font=FONT, language="bn", align="center", spacing=6)
    measure = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    left, top, right, bottom = measure.multiline_textbbox((0, 0), text, **options)
    picture = Image.new("RGBA", (int(right - left) + 12, int(bottom - top) + 10))
    ImageDraw.Draw(picture).multiline_text((6 - left, 5 - top), text, fill=colour, **options)
    widget.picture = ImageTk.PhotoImage(picture, master=widget)  # keep a reference
    widget.config(image=widget.picture)
