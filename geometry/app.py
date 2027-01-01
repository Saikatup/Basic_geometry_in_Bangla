import tkinter as tk
import turtle
from pathlib import Path

from . import voice
from .bangla import set_text
from .lessons import CATEGORIES

CONTENT = Path(__file__).resolve().parent.parent / "content"


class GeometryApp:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("জ্যামিতি শেখার আয়োজনে স্বাগতম")
        self.buttons = []

        menu = tk.Frame(self.window)
        menu.grid(row=0, column=0, rowspan=3, sticky="ns")
        self.topics = tk.Frame(self.window)
        self.topics.grid(row=0, column=1, sticky="ew")
        canvas = tk.Canvas(self.window, width=1355, height=720)
        canvas.grid(row=1, column=1)
        self.description = tk.Label(self.window)
        self.description.grid(row=2, column=1)
        self.window.rowconfigure(2, minsize=110)
        self.pen = turtle.RawTurtle(canvas)
        self.current = None
        self._button(self.window, "আবার শুনুন", "white", "black",
                     self.replay).grid(row=3, column=1)

        for name, bg, fg, lessons in CATEGORIES:
            self._button(menu, name, bg, fg,
                         lambda c=(bg, fg, lessons): self.show_topics(*c)).pack(fill="x")

    def _button(self, parent, text, bg, fg, command):
        button = tk.Button(parent, bg=bg, activebackground=bg, command=command)
        set_text(button, text, fg)
        self.buttons.append(button)
        return button

    def show_topics(self, bg, fg, lessons):
        for old in self.topics.winfo_children():
            self.buttons.remove(old)
            old.destroy()
        for item in lessons:
            self._button(self.topics, item["name"], bg, fg,
                         lambda i=item: self.draw(i)).pack(side="left", expand=True, fill="x")

    def replay(self):
        if self.current:
            voice.play(self.current)

    def _set_buttons(self, state):
        for button in self.buttons:
            button.config(state=state)

    def draw(self, item):
        # Buttons stay disabled so a second click cannot interrupt the animation.
        self._set_buttons("disabled")
        voice.stop()
        self.current = None
        try:
            set_text(self.description, "")
            pen = self.pen
            pen.reset()
            pen.speed(2)
            pen.pensize(item["width"])
            pen.pencolor(item["color"])
            pen.penup()
            x, y = item["start"]
            pen.goto(x, y - 100)  # keeps every shape inside the canvas
            pen.pendown()
            if item["fill"]:
                pen.fillcolor(item["fill"])
                pen.begin_fill()
            for action, *args in item["steps"]:
                getattr(pen, action)(*args)
            if item["fill"]:
                pen.end_fill()
            pen.hideturtle()
            path = CONTENT / f"{item['text']}.txt"
            set_text(self.description, path.read_text(encoding="utf-8").strip(), width=760)
            self.current = item["text"]
            voice.play(self.current)
            self._set_buttons("normal")
        except (turtle.Terminator, tk.TclError):
            pass  # the window was closed while drawing
        except OSError:
            set_text(self.description, "লেখাটি পাওয়া যায়নি।")
            self._set_buttons("normal")

    def run(self):
        self.window.mainloop()
