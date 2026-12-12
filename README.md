# 🤖 Robot Playground

A cartoon robot you control with real Python, made for an Hour of Code project.

```python
say("Hello! I'm Robo!")
for i in range(3):
    wave()
spin()
sick()
splits()
face("cool")
```

Python runs right in the browser (using [Pyodide](https://pyodide.org)), so it works on an iPad with no install.

## Commands

`say()` / `print()`, `wave()`, `dance()`, `jump()`, `spin()`, `sick()`, `splits()`, `beep()`,
`color("pink")`, `face("happy" | "sad" | "surprised" | "sleepy" | "love" | "cool")`, `wait(seconds)`

## Files

- `docs/robot_commands.py`: what each robot command means, in plain Python. Start here!
- `docs/index.html`: the page, the robot, and its animations
- `docs/worker.js`: runs Python in the background so the page never freezes
- `robot.py`: run `python3 robot.py` to use it on this computer at http://localhost:8000

## Adding a new move

1. Add a function to `docs/robot_commands.py` (copy `wave()`) and add it to `COMMANDS`.
2. Add an animation with the same name to `moves` in `docs/index.html`.
