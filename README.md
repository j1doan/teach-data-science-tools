# Data Science Tools and Skills

[Course number], UC San Diego, Winter 2027. An informal seminar with no grade on the software tools of Data Science classes. One project, `movie-stats` on the MovieLens ml-latest-small dataset, grows through the first seven weeks. The final two weeks cover internship interviews.

| Item | Detail |
|----|----|
| Instructor | [Instructor name and contact] |
| Meetings | Planned for Tuesday and Thursday, 3:30 to 5:00 p.m., January 5 to March 11, 2027. Time to be confirmed |
| Location | To be confirmed |
| Audience | Freshman and sophomore Data Science students |
| Prerequisite | Python programming. The course assumes no other experience. |
| Length | Seven weeks with two 90-minute meetings per week |
| Meeting 1 of each week | Instruction in blocks of 15 to 45 minutes, each with guided steps on the student's laptop |
| Meeting 2 of each week | A 10-minute individual check on the Meeting 1 material, then instruction and a lab |
| Individual check | Three short written questions that each student answers alone with the laptop closed |
| Work outside class | About one hour per week to repeat the guided steps and finish the lab |
| Equipment | A laptop running Windows, macOS or Linux |
| Assessment | Seven individual checks and seven lab outputs added to the course project |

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

Details are in `syllabus/syllabus.tex` and `syllabus/project.tex`. See [REQUIREMENTS.md](REQUIREMENTS.md) for software.

## Repository layout

| Path | Contents |
|----|----|
| `syllabus/` | Syllabus and course project |
| `slides/` | 20 decks with speaker notes and the shared preamble |
| `starter/` | Starter code from the worksheets and slides, and the supplied scripts |
| `handouts/week_N/` | Student worksheets |
| `instructor/week_N/` | Instructor notes and answer keys |
| `instructor/data/` | Synthetic practice data generator |
| `instructor/movie-stats/` | Reference solution of the course project |
| `lecturenotes.tex` | Shared look of the syllabus, worksheets and instructor files |
| `scripts/` | Attendance QR code and tally scripts |

Answer keys are part of this repository. Keep it private while the course runs, or remove `instructor/` before publishing.

## Building

Run each command from the folder that holds the file, twice for slides and three times for the rest so that page counts and contents settle.

| Documents | Command |
|----|----|
| Slides | `lualatex FILE.tex` |
| Syllabus, worksheets, instructor files | `xelatex FILE.tex` |

Slides show speaker notes on a second screen. For an audience-only PDF, comment out `\setbeameroption{show notes on second screen=right}` in `slides/preamble.tex`.

The reference project is tested by running `python -m pytest .` in `instructor/movie-stats/`.

Synthetic practice data comes from `python instructor/data/make_data.py`.

## Attendance

Students are asked to commit to attending the meetings regularly. Attendance is not graded. The sign-in code on the title slide of each deck is optional and shows a placeholder until `python scripts/make_qr_attendance.py` is run with a form link and the slides are rebuilt. The older `scripts/attendance.py` prints a pass list from the retired course and is not used.

## License

[Educational Community License, Version 2.0](LICENSE).
