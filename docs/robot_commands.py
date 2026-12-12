# =====================================================================
#  🤖 ROBOT COMMANDS
#
#  This file teaches the robot what each command means.
#  When you write wave() in the playground, Python runs the
#  wave() below. It adds "wave" to the robot's to-do list,
#  and the web page acts it out!
#
#  Want a brand new move? Copy one of these, give it a new name,
#  and add it to COMMANDS at the bottom of this list.
# =====================================================================


def say(*words):
    """Make the robot talk."""
    do("say", text=" ".join(str(word) for word in words))


def wave():
    """Wave hello!"""
    do("wave")


def dance():
    """Do a little dance."""
    do("dance")


def jump():
    """Jump up in the air."""
    do("jump")


def spin():
    """Spin all the way around."""
    do("spin")


def sick():
    """Feel dizzy and sick for a second (try it after spin!)."""
    do("sick")


def splits():
    """Do the splits!"""
    do("splits")


def color(name):
    """Change the robot's color, like color("pink")."""
    do("color", value=str(name))


def face(mood):
    """Change the face: "happy", "sad", "surprised", "sleepy", "love", or "cool"."""
    do("face", value=str(mood))


def beep():
    """Beep boop!"""
    do("beep")


def wait(seconds=1):
    """Stand still for a moment."""
    do("wait", seconds=max(0, min(float(seconds), 5)))


# These are the words you can use in the playground.
# print() makes the robot talk too!
COMMANDS = {
    "say": say,
    "print": say,
    "wave": wave,
    "dance": dance,
    "jump": jump,
    "spin": spin,
    "sick": sick,
    "splits": splits,
    "color": color,
    "face": face,
    "beep": beep,
    "wait": wait,
}


# =====================================================================
#  🔧 Grown-up stuff below: the machinery that runs your code.
# =====================================================================

import json
import sys
import traceback

MAX_ACTIONS = 300
actions = []


class TooManyThings(Exception):
    pass


def do(kind, **info):
    """Add one thing to the robot's to-do list."""
    if len(actions) >= MAX_ACTIONS:
        raise TooManyThings()
    info["do"] = kind
    # Remember which line of the kid's code asked for this, so the page can light it up
    frame = sys._getframe(1)
    while frame and frame.f_code.co_filename != "my_code":
        frame = frame.f_back
    info["line"] = frame.f_lineno if frame else None
    actions.append(info)


FRIENDLY = {
    "NameError": "I don't know that word. Check the spelling!",
    "SyntaxError": "Something is typed funny. Check your ( ) and \" \" marks.",
    "IndentationError": "The spaces at the start of a line look wrong.",
    "TypeError": "A command got the wrong kind of thing inside its ( ).",
    "ValueError": "A command got a value it didn't understand.",
}


def run_kid_code(code):
    """Run the code from the playground and return the to-do list as JSON."""
    actions.clear()
    error = None
    try:
        exec(compile(code, "my_code", "exec"), {"__name__": "__main__", **COMMANDS})
    except TooManyThings:
        error = {"line": None,
                 "message": f"Whoa, that's a LOT of things! The robot stopped after {MAX_ACTIONS}."}
    except SyntaxError as e:
        kind = type(e).__name__
        error = {"line": e.lineno, "message": FRIENDLY.get(kind, "Something is typed funny."),
                 "detail": f"{kind}: {e.msg}"}
    except Exception as e:
        kind = type(e).__name__
        line = None
        for frame in traceback.extract_tb(e.__traceback__):
            if frame.filename == "my_code":
                line = frame.lineno
        error = {"line": line, "message": FRIENDLY.get(kind, "Oops, something went wrong."),
                 "detail": f"{kind}: {e}"}
    return json.dumps({"actions": list(actions), "error": error})
