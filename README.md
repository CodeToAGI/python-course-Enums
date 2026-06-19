# CodeToAGI — Episode 37: Enums Deep Dive

Python `Enum`, `IntEnum`, `StrEnum`, `Flag`, `auto()` — typo-proof
constants, state machines, and bitmask permissions.

## What's in this folder

| File                | Description                                                  |
| -------------------- | -------------------------------------------------------------- |
| `manim_ep37.py`       | Manim animation scenes for the episode (intro overlap fixed). |
| `EP37_CHALLENGE.md`   | The episode's challenge — door state machine — with a reference solution. |

## Topics Covered

- What an `Enum` is, and why it beats raw strings for constants
- `auto()` — automatic value assignment
- `IntEnum` and `StrEnum` — interoperating with `int` and `str`
- `Flag` — combinable bitmask permissions
- Iteration and membership testing on Enums
- A live-built traffic-light state machine
- Common Enum mistakes (duplicate values, bad comparisons, mutable members)

## Fix Notes

The `Intro` scene previously had a rendering overlap where the red
"typo bug" callout box rendered on top of the avatar circle instead
of clearing before it. This has been fixed — see the callout box
positioning and fade-out in `manim_ep37.py`.

## Challenge

Try the **Door State Machine** challenge from the video — full
instructions and a worked solution are in
[`EP37_CHALLENGE.md`](./EP37_CHALLENGE.md).

---

📺 Watch the episode: CodeToAGI — Episode 37
🔔 More episodes: [CodeToAGI](https://www.youtube.com/@CodeToAGI)
