"""All lessons as data. To add a shape, add an entry here and a text file in content/."""


def F(d): return ("forward", d)
def L(a): return ("left", a)
def R(a): return ("right", a)


def lesson(name, text, start, steps, color="black", fill=None, width=3):
    return dict(name=name, text=text, start=start, steps=steps,
                color=color, fill=fill, width=width)


# (menu name, button background, button text colour, lessons)
CATEGORIES = [
    ("বিন্দু", "red", "white", [
        lesson("বিন্দু", "point", (-20, 150), [("dot", 10)], "red"),
    ]),
    ("রেখা", "navy blue", "white", [
        lesson("সরলরেখা", "line", (-150, 150), [F(150)], "blue"),
        lesson("বক্ররেখা", "curve_line", (-50, 100), [R(90), ("circle", -100, -180)], "red"),
    ]),
    ("কোণ", "light green", "black", [
        lesson("কোণ", "angle", (-160, 70), [F(150), L(140), F(150)], "blue"),
        lesson("সমকোণ", "right_angle", (-160, 70), [F(200), L(180), F(100), R(90), F(200)], "blue"),
        lesson("সরলকোণ", "straight_angle", (-160, 90),
               [F(220), L(180), F(90), R(90), ("circle", 30, 180)], "blue"),
        lesson("সূক্ষ্মকোণ", "acute_angle", (-160, 90), [F(180), L(130), F(180)], "blue"),
        lesson("স্থূলকোণ", "obtuse_angle", (-160, 70), [F(180), L(60), F(180)], "blue"),
    ]),
    ("ত্রিভুজ", "orange", "black", [
        lesson("সমবাহু ত্রিভুজ", "equilateral_triangle", (-180, 0),
               [F(250), L(120), F(250), L(120), F(250)], fill="yellow"),
        lesson("সমকোণী ত্রিভুজ", "right_triangle", (-180, 50),
               [F(160), L(90), F(130), L(129), F(205)], fill="orange"),
        lesson("স্থূলকোণী ত্রিভুজ", "obtuse_triangle", (-180, 50),
               [F(200), L(60), F(150), L(145), F(309)], fill="red"),
        lesson("বিষমবাহু ত্রিভুজ", "scalene_triangle", (-180, 50),
               [F(300), L(120), F(150), L(90), F(260)], fill="green"),
    ]),
    ("চতুর্ভুজ", "green", "white", [
        lesson("বর্গক্ষেত্র", "square", (-180, 70), [F(150), L(90)] * 4, fill="green"),
        lesson("আয়তক্ষেত্র", "rectangle", (-180, 85), [F(250), L(90), F(150), L(90)] * 2, fill="red"),
        lesson("সামান্তরিক", "parallelogram", (-180, 80), [F(250), L(60), F(150), L(120)] * 2, fill="coral"),
        lesson("রম্বস", "rhombus", (-180, 70), [F(150), L(120), F(150), L(60)] * 2, fill="yellow"),
        lesson("ট্রাপিজিয়াম", "trapezium", (-180, 85),
               [F(250), L(120), F(120), L(60), F(130), L(60), F(120)], fill="blue"),
    ]),
    ("বৃত্ত", "violet", "black", [
        lesson("বৃত্ত", "circle", (-40, 100),
               [("circle", 100), ("penup",), L(90), F(100), ("dot", 7)], "blue"),
    ]),
]
