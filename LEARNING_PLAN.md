# Python Crash Course: my learning plan

- **Time:** about 1 hour a day, 5 days a week.
- **Weeks 1–4:** learn the basics (Chapters 1–11).
- **Weeks 5–7:** build one project.

If a day takes two days, that is fine. Follow the order, not the calendar.

**Finding a page:** page numbers here are the ones printed in the book. In your PDF viewer, add 33 (page 20 in the book is page 53 in the PDF).

## Why this is faster

- You do 51 chosen exercises from Part I instead of all 123.
- You skip pages about Python 2, Windows, Linux and old tools.
- You start one project, not three.

## How to use each hour

1. **5 min:** without looking, rewrite one small thing from yesterday.
2. **20 min:** read the pages. Type the examples yourself; do not copy and paste.
3. **30 min:** do the exercises. Before you run the code, guess what it will print.
4. **5 min:** write one line about what confused you.

**When you are stuck:** read the last line of the error first. Try for 15 minutes, then ask Claude for a *hint*, not the answer. To watch code run step by step, paste it into <https://pythontutor.com>.

## Your book is from 2016: use these changes

| Book | Do this instead |
|---|---|
| `"Hi " + name + str(age)` | `f"Hi {name} {age}"` (an "f-string", much easier) |
| Boxes about Python 2.7 | Skip them |
| Geany or Sublime Text | Use VS Code, which you already have |
| `python` in the terminal | `python3` |
| `OrderedDict` (p. 184–186) | Skip it. Normal dictionaries now keep their order |
| `super(Bullet, self).__init__()` (p. 258) | `super().__init__()` |
| `pip install --user ...` | Use a virtual environment (see "Weeks 5–7") |

## Week 1: values and lists

- [ ] **Day 1.** Read p. 15–25: running programs, variables, strings. Do 1-2, 2-1, 2-3, 2-4.
- [ ] **Day 2.** Read p. 26–34: numbers and comments. Practise f-strings. Do 2-7, 2-8, 2-9.
- [ ] **Day 3.** Read p. 37–47: lists. Do 3-1, 3-4, 3-5, 3-6, 3-7 (one program that grows).
- [ ] **Day 4.** Read p. 47–60: sorting lists and `for` loops. Do 3-8, 4-1.
- [ ] **Day 5.** Read p. 61–74: `range()`, slices, tuples. Do 4-7, 4-9, 4-10.

**Check:** can you make a list of 5 names and print a greeting for each one, without the book?

## Week 2: decisions, dictionaries, input

- [ ] **Day 6.** Read p. 75–89: `if`, `elif`, `else`. Do 5-5, 5-6.
- [ ] **Day 7.** Read p. 89–94: `if` with lists. Do 5-8, 5-10.
- [ ] **Day 8.** Read p. 95–108: dictionaries. Do 6-1, 6-5, 6-6.
- [ ] **Day 9.** Read p. 109–115: lists and dictionaries inside each other. Do 6-7, 6-11.
- [ ] **Day 10.** Read p. 117–131: `input()` and `while`. Do 7-4, 7-5, 7-10.

**Check:** build a number guessing game that says "too low" or "too high". To pick the number:

```python
from random import randint
secret = randint(1, 100)
```

## Week 3: functions and classes (the hardest week, so go slowly)

- [ ] **Day 11.** Read p. 133–146: functions and `return`. Do 8-3, 8-6, 8-7.
- [ ] **Day 12.** Read p. 147–160: lists in functions, modules. Do 8-10, 8-12, 8-15.
- [ ] **Day 13.** Read p. 161–171: classes. Do 9-1, 9-4, 9-3.
- [ ] **Day 14.** Read p. 172–178: inheritance. Do 9-6, 9-7.
- [ ] **Day 15.** Read p. 179–184 and 186–187: importing classes. Do 9-10, 9-14.

**Check:** rewrite the guessing game using functions. Can you explain the difference between `print` and `return`?

## Week 4: files, errors, tests

- [ ] **Day 16.** Read p. 189–199: reading and writing files. Do 10-1, 10-4.
- [ ] **Day 17.** Read p. 200–208: handling errors. Do 10-6, 10-7, 10-8.
- [ ] **Day 18.** Read p. 208–214: saving data with JSON. Do 10-11, 10-12.
- [ ] **Day 19.** Read p. 215–228: tests. Do 11-1, 11-2.
- [ ] **Day 20.** Build an expense tracker without the book. It should add an expense, show the total, save to a file, and not crash on bad input.

**Check:** if the expense tracker works, you know the basics and are ready for a project.

## Weeks 5–7: choose ONE project

| Project | Chapters | Choose it if you like | How well the 2016 book works today |
|---|---|---|---|
| **Data charts (start here)** | 15–17 | Data, charts, office work | Mostly fine; skip the world map |
| **Alien Invasion game** | 12–14 | Games | Needs a different install (below) |
| **Django website** | 18–20 | Websites | Many code changes; do it last |

First, set up a virtual environment in this folder. You create it once:

```bash
python3 -m venv .venv
```

Run this each time you open a new terminal:

```bash
source .venv/bin/activate
```

### Data charts (recommended)

Install: `pip install matplotlib pygal requests`

- [ ] **Week 5:** Chapter 15, p. 321–347. Do 15-1, 15-2, 15-6.
- [ ] **Week 6:** Chapter 16, p. 349–362 only (weather data). Do 16-2. Skip the world map (p. 362–375): its code no longer works with current Pygal.
- [ ] **Week 7:** Chapter 17, p. 377–393 (live data from GitHub). Do 17-1. Then chart your expense tracker data.

### Alien Invasion game

Install: `pip install pygame-ce`. The original `pygame` has no ready-made install for your Python 3.14. The code still says `import pygame`.

- [ ] **Week 5:** Chapter 12, p. 235–264.
- [ ] **Week 6:** Chapter 13, p. 265–290.
- [ ] **Week 7:** Chapter 14, p. 291–317. Then add one idea of your own (14-6).

### Django website

The book uses Django 1.8, and its code will not run on today's version without changes. `url()` is now `path()`, `ForeignKey` needs `on_delete`, and Heroku is no longer free. Use the code from the book's newer 3rd edition as your guide: <https://ehmatthes.github.io/pcc_3e/>.

## Keeping your files tidy

Make one folder per chapter and name each file after its exercise:

```text
ch02/ex_2_3.py
ch03/ex_3_4.py
```

Free files and extra help for your edition: <https://ehmatthes.github.io/pcc/>
