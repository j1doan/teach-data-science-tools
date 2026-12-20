# Data Science Tools and Skills

This is an informal seminar at UC San Diego for Data Science freshmen and the occasional sophomore. It teaches the software tools that Data Science classes expect students to know, such as the terminal, Git, testing, Docker and SQL. Nothing is graded, and there is no attendance requirement, although students are asked to come regularly.

The only prerequisite is Python. Students need a laptop that runs Windows, macOS or Linux. Windows students install Ubuntu through WSL and type every command there.

Over the first eight weeks every student builds one small project, `movie-stats`, which reports statistics on the MovieLens ml-latest-small ratings. Each week adds one piece to it, so the tools are used together and earlier weeks get repeated. The last two weeks cover internship interviews.

The seminar is planned for Winter 2027, on Tuesdays and Thursdays from 11 a.m. to 1 p.m., from January 5 to March 11. The slide decks are written for 90 minutes of class time. The room is not confirmed yet. The instructor name and contact details are still to be filled in.

## How a meeting runs

Every meeting has a slide deck, a web page for the students and an instructor guide for the TAs. All three follow the same order, and they all use the same section numbers.

### What the presenter does

The presenter lectures from the slide deck for that meeting. The speaker notes are a script that can be read aloud, and they show on a second screen. The deck alternates between short stretches of lecture and pause slides. A pause slide names the web page and the section to open, for example "Open w03-tue, section 2". The presenter tells the students to open that section, waits while they work, and asks for a raised hand once each student's output matches. When most hands are up, the presenter goes back to the lecture. The next pause slide points to the next section, and so on until the 90 minutes are over.

From Week 1 to Week 7, the Thursday meeting opens with a 10-minute warm-up that revisits Tuesday. It is ungraded.

### What the students do

Each student has the `web` folder on the laptop and opens the page for the day in a browser. Each page has these parts, from top to bottom:

- An overview with a short story and the goals of the meeting.
- An explanation of the tool in a few sentences.
- A "Run It" box that lists the commands to type. Students type these in their own terminal, on their own machine, and read the real output on their own screen. On the first day they also download the MovieLens data from the terminal. For Weeks 1 to 7, a "Project and starter files" heading names the week of the Course Project (`syllabus/project.pdf`) that the meeting adds to. It also names the files to copy from the `starter` folder. Students copy only `top_movies.py`, `load_db.py`, `run_sql.py` and `read_sql.py` and type every other file.
- An optional, collapsed practice simulator. It is a pretend terminal for students who want to try a command safely before typing it for real. Nothing in it touches the student's files.
- Templates that can be copied.
- The numbered sections of "Your Turn". These are the questions. Each one asks the student to run something and write down what they see.

A student answers the questions in the page and presses "Check my answers" at the bottom of each section. The page marks each answer green or red. A close answer with a small typo still counts as correct. After a miss, the student can press "Show answer" to see the model answer. For open-ended questions the student compares their answer with the model answer and presses "Mine matches". Answers are saved in the browser on that laptop only, and nobody collects them.

### What the TAs do

TAs walk around the room while the students work, and they help anyone whose output does not match. Each guide's Before class list has a Project bullet that names the project week and the starter files. Each meeting has one instructor guide, which is written for a TA who does not know the material as well as the presenter. The guide follows the web page section by section. For every section it says what the students are doing, what the output should look like, which questions students tend to ask with short answers, and which mistakes are common with their fixes. The answers to the questions are at the end of the guide. TAs do not hand anything out.

### Who gets which handout

| Person | What they get |
|----|----|
| Students | The `web` folder, which holds the 20 pages and one style file. They can also take home the one-page cheat sheet for each meeting from `handouts/`. They also receive the `starter` folder, the syllabus and the project description (`syllabus/project.pdf`) at the start of the course. Each web page names the project week it adds to and the starter files to copy. |
| TAs | The instructor guide for each meeting, and access to the same web pages and cheat sheets as the students. |
| Presenter | The slide deck for each meeting, the instructor guides, and the reference project in `instructor/movie-stats/`. |

There are no printed worksheets and no blank answer sheets. The web page is the only place where students write their answers.

## Schedule

| No. | Week | Date | Topic |
|----|----|----|----|
| 1 | 1 | Tu Jan 5 | Files and folders |
| 2 | 1 | Th Jan 7 | File search and a first script |
| 3 | 2 | Tu Jan 12 | VS Code, virtual environments and scripts |
| 4 | 2 | Th Jan 14 | Tracebacks, debugger and notebooks |
| 5 | 3 | Tu Jan 19 | Git local history |
| 6 | 3 | Th Jan 21 | GitHub and README files |
| 7 | 4 | Tu Jan 26 | Tests and docstrings |
| 8 | 4 | Th Jan 28 | AI coding assistants |
| 9 | 5 | Tu Feb 2 | Docker containers |
| 10 | 5 | Th Feb 4 | Docker images |
| 11 | 6 | Tu Feb 9 | SSH, file copies and tmux |
| 12 | 6 | Th Feb 11 | Jobs on DSMLP |
| 13 | 7 | Tu Feb 16 | SQL selection and aggregates |
| 14 | 7 | Th Feb 18 | SQL joins and Python queries |
| 15 | 8 | Tu Feb 23 | Fresh clone with a partner |
| 16 | 8 | Th Feb 25 | Fixes and final submission |
| 17 | 9 | Tu Mar 2 | Internship interviews, profile and resume |
| 18 | 9 | Th Mar 4 | Behavioral and technical explanation |
| 19 | 10 | Tu Mar 9 | Mock interviews on project code |
| 20 | 10 | Th Mar 11 | Mock interviews on project tools |

The syllabus is in `syllabus/syllabus.tex` and the project description is in `syllabus/project.tex`. The software students need is listed in [REQUIREMENTS.md](REQUIREMENTS.md).

## What is in this repository

| Folder or file | What it holds |
|----|----|
| `syllabus/` | The syllabus and the course project description. |
| `slides/` | The 20 slide decks with their speaker notes, and the shared preamble. |
| `web/` | The 20 student web pages and `style.css`. This is the folder students download. It is built by a script, so it is never edited by hand. |
| `web_src/week_N/` | The question lists that the web pages are built from. Edit these to change the questions. |
| `scripts/` | The script that builds the web pages, the text of their Run It boxes and shared page code, plus the cheat sheet and note checking scripts. |
| `handouts/week_N/` | The one-page cheat sheets that students take home. |
| `instructor/week_N/` | The instructor guide for each meeting, plus the reference project and the generator for the synthetic practice data. |
| `starter/` | Starter code and the supplied scripts. Students receive this folder with `web/` at the start of the course, and the Run It section of each web page names the files to copy. |
| `lecturenotes.tex` | The shared look of the syllabus, the cheat sheets and the instructor guides. |

The instructor guides contain the answer keys, and the web pages use those keys to check answers. Keep the repository private while the course runs, or remove `instructor/` before sharing it.

## Building

Run each command from the folder that holds the file. Slides need two runs and the other documents need three, so that page numbers and references settle.

| What | Command |
|----|----|
| Slides | `lualatex FILE.tex` |
| Syllabus, cheat sheets and instructor guides | `xelatex FILE.tex` |
| Web pages | `python scripts/build_web.py` |
| Cheat sheets | `python scripts/make_cheatsheets.py`, then `xelatex` in each `handouts/week_N/` |

Rebuild the web pages after changing a question in `web_src/` or an answer key in `instructor/`. The slides show speaker notes on a second screen. For a PDF without notes, comment out `\setbeameroption{show notes on second screen=right}` in `slides/preamble.tex`.

To check the work, run `python scripts/lint_notes.py` for the speaker notes, `python -m pytest scripts` and `python scripts/smoke_web.py` for the web pages, and `python -m pytest .` inside `instructor/movie-stats/` for the reference project. The synthetic practice data comes from `python instructor/data/make_data.py`.

## License

[Educational Community License, Version 2.0](LICENSE).
