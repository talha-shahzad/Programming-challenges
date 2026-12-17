<div align="center">

# Programming Challenges

**My solutions to coding interview problems, written in Python.**

A small, growing collection of problems I have worked through, each with a short note on the approach.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)

</div>

---

## Overview

Solutions are grouped by the platform the problem comes from. Each folder holds the solution files and a notes file that explains the approach in plain words.

## Contents

### Educative.io

Folder: [`educative,io/`](educative%2Cio/) (approach notes in [`REAME.md`](educative%2Cio/REAME.md))

| Problem | What the solution does | File |
| --- | --- | --- |
| Strobogrammatic Number | `is_strobogrammatic(num)` takes a number as a string. It returns `False` if any digit is 2, 3, 4, 5 or 7 (digits that cannot be read upside down), then swaps characters from both ends towards the middle and compares the result with the input. | [`strobogrammatic_number.py`](educative%2Cio/strobogrammatic_number.py) |

## Running a solution

Each file defines a function and has no `main` block, so import it and call it:

```bash
git clone https://github.com/talha-shahzad/Programming-challenges.git
cd Programming-challenges/educative,io
python -c "from strobogrammatic_number import is_strobogrammatic; print(is_strobogrammatic('69'))"
```

Requires Python 3. No third-party packages are used.

## Layout

```
Programming-challenges/
└── educative,io/
    ├── REAME.md                    # approach notes
    └── strobogrammatic_number.py
```
