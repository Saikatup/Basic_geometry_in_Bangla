# Basic Geometry in Bangla

1st to 5th grade geometry from the NCTB curriculum, animated with tkinter.
Each lesson shows text and can read it aloud.

## Run

    python main.py

Needs Python 3 with tkinter, a Bangla font and `pip install pillow`.

## Voice

    pip install pygame-ce gtts
    python make_audio.py

Run `make_audio.py` once with internet; playback then works offline.
To use a teacher's voice, put MP3s in `audio/` named like the files in `content/`
(for example `square.mp3`). After editing a lesson text, delete its MP3 and run again.

## Layout

    main.py              entry point
    geometry/app.py      window, buttons, animation
    geometry/lessons.py  menu and shape definitions
    content/             Bangla lesson text (UTF-8)
    images/              screenshots of the earlier version
