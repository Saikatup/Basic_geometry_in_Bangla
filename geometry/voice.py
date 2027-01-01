"""Plays audio/<name>.mp3. Stays silent if pygame, a sound device or the file is missing."""
from pathlib import Path

AUDIO = Path(__file__).resolve().parent.parent / "audio"

try:
    import pygame
    pygame.mixer.init()
except Exception:  # not installed, or no sound device
    pygame = None


def stop():
    if pygame:
        pygame.mixer.music.stop()


def play(name):
    """Return True if the narration started."""
    path = AUDIO / f"{name}.mp3"
    if not pygame or not path.exists():
        return False
    try:
        pygame.mixer.music.load(str(path))
        pygame.mixer.music.play()
    except pygame.error:
        return False
    return True
