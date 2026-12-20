"""One-time rewrite of the speaker notes in slides/NN_*.tex for the web-folder format.

The worksheet is now the web page of the meeting (web/wNN-day.html), so every note that sent students to the
worksheet points to the page, each deck opens the page in its title note, and one or two notes per deck cue the
interactive Demonstration at the moment it fits. Run with --dry to print the changes without writing.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lint_notes import notes  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
PAGES = {i + 1: f"w{(i // 2) + 1:02d}-{'tue' if i % 2 == 0 else 'thu'}.html" for i in range(20)}

# Exact sentences that need more than a word swap. (deck, start minute) -> [(old, new)]
MANUAL = {
    (1, 0): [("then you try it on your own laptop with a worksheet.", "then you try it on your own laptop with the web page for that day.")],
    (4, 1): [("Hand out the worksheet and have everyone shut their laptops.", "Show Part 1 of the web page on the projector and have everyone shut their laptops. Students answer in their heads or on scrap paper.")],
    (6, 1): [("Grab your worksheet and try the three questions in Part 1 on your own, with your laptop closed.", "Look at the projector, where Part 1 of the web page is showing. Try the three questions on your own, with your laptop closed.")],
    (8, 1): [("Flip to Part 1 of the worksheet and answer the three questions on your own, laptop closed.", "Look at the projector, where Part 1 of the web page is showing, and answer the three questions on your own, laptop closed.")],
    (14, 1): [("Grab the worksheet and work on your own through Part 1.", "Look at the projector, where Part 1 of the web page is showing, and work on your own through it.")],
    (14, 22): [("write your guess in the worksheet margin", "write your guess on scrap paper")],
    (18, 0): [("You can keep your laptop closed for now, but grab a pen, since there's a worksheet later.", "You can keep your laptop closed for now. We'll open the web page when we get to Part 1.")],
    (19, 5): [("A packet is just one printed page of the worksheet.", "A packet is just one closed box at the end of the web page.")],
    (19, 11): [("Write it at the top of your worksheet.", "Copy it into your notes.")],
    (19, 35): [("Then write the change on your own worksheet.", "Then type the change into your answers on the web page.")],
    (19, 37): [("turn your worksheet face down", "close the web page so the packet stays hidden")],
    (15, 87): [("Bring the same laptop, your list and your worksheet.", "Bring the same laptop, your list and the web folder.")],
    (20, 7): [("Your worksheet has room to draft answers in this exact order, one line per part.", "The web page has boxes to draft answers in this exact order, one line per part.")],
    (9, 6): [("starting at Part 1 on your sheet", "starting at Part 1 on the web page")],
}

RULES = [
    (r"Grab (?:your |the )?worksheet and (?:turn|head) to Part (\d+)", r"Open the web page and scroll to Part \1"),
    (r"Grab Part (\d+) of the worksheet", r"Open Part \1 on the web page"),
    (r"Open (?:your|the) worksheet to Part (\d+)", r"On the web page, scroll to Part \1"),
    (r"Flip to Part (\d+) of the worksheet", r"Scroll to Part \1 on the web page"),
    (r"Head to Part (\d+) of the worksheet", r"Scroll to Part \1 on the web page"),
    (r"(?i)\bflip to Part", "Scroll to Part"),
    (r"Part (\d+) of the worksheet", r"Part \1 on the web page"),
    (r"(?:on|onto) your worksheet", "on the web page"),
    (r"\byour worksheet\b", "the web page"),
    (r"worksheet's", "web page's"),
    (r"\bthe worksheet\b", "the web page"),
    (r"\bworksheet\b", "web page"),
]

D = r"Open the Demonstration on the web page. "
CUES = {
    (1, 37): D + r"The practice terminal holds a pretend laptop for Maria. Try \texttt{pwd}, \texttt{ls}, \texttt{cd practice}, \texttt{cd ..} and \texttt{cd \textasciitilde}, and watch the folder tree under the terminal. Before each Enter, ask the person beside you where you will end up.",
    (2, 18): D + r"In the box called Searching with grep, change the pattern, then tick the count, ignore case and invert boxes one at a time. The command line above the result changes with each box.",
    (2, 49): r"Switch to the second box of the Demonstration, called stats.py by hand. Change a rating and watch the three output lines. Then delete every row below the header and read the error.",
    (3, 27): D + r'Press the buttons in order, then run \texttt{python3 -c "import pandas"} before and after you activate the environment. The terminal shows which Python answers.',
    (4, 12): D + r"The first box is a traceback. Click the headline, then the line that divides, then the line that started everything, and read the feedback each time.",
    (4, 27): r"Back in the Demonstration, find the stepper box. Press Step and watch the variables panel until the error appears.",
    (5, 25): D + r"In the practice terminal, run \texttt{git init}, \texttt{git add .} and a commit, then tick the \texttt{.gitignore} box and repeat. Watch which items reach the history.",
    (6, 12): D + r"Press \texttt{git commit} a few times, then \texttt{git push}, then Laptop dies. Count the commits that survive, then press New laptop and see what comes back.",
    (7, 26): D + r"Pick each version of \texttt{mean\_rating} in turn and press the pytest button. Read which tests fail and why.",
    (8, 34): D + r"Use the second box, Checking the answer. Run the tests on the assistant's code, then pick a fix and run them again.",
    (8, 50): r"Now the first box of the Demonstration, the request builder. Change the fields and watch the request take shape.",
    (9, 22): D + r"In the box called Recipe and meals, press \texttt{docker run python} twice, write \texttt{note.txt} in one container and check for it in the other.",
    (9, 60): r"Back in the Demonstration, tick the box that shares the folder \texttt{work}, then repeat the write and the check.",
    (10, 69): D + r"Choose what changed, then read which layers rebuild. Tick the instructor variant and compare.",
    (11, 47): D + r"Run \texttt{sleep 600} before you use tmux, then press Close the laptop lid. Log in again, start a tmux session, run the job there and try the lid again.",
    (12, 50): D + r"Start the job with and without the tmux box ticked, then press Close the terminal. Compare the two output files.",
    (13, 60): D + r"Choose \texttt{COUNT(*)}, tick \texttt{GROUP BY} and \texttt{WHERE}, and watch the SQL and the result change together.",
    (14, 22): D + r"Switch between no join, \texttt{INNER JOIN} and \texttt{LEFT JOIN} and see which rows appear and which disappear.",
    (15, 17): D + r"Untick items of the pretend README and see where the simulated teammate stops.",
    (16, 73): D + r"The checklist matches the names on this slide. Tick each item as you look at your own GitHub page.",
    (17, 10): D + r"Use the README front page check, and edit the text until all five checks pass.",
    (17, 47): r"Back in the Demonstration, type a draft bullet into the Bullet check and see which rules it passes.",
    (18, 9): D + r"The STAR builder joins your four boxes and estimates the time at speaking pace. Try a draft now, so you know how long it takes.",
    (19, 7): D + r"The round clock and the four buttons are the observer sheet. Observers, keep it open on your own laptop during each round.",
    (20, 13): D + r"Press Draw a card, answer aloud in the answer shape, then press Reveal the analogy.",
}
OBSERVER = r" Observer, open the Demonstration on your own laptop and use the round clock and the four buttons to log what you see."


def title_cue(deck):
    page = r"\texttt{" + PAGES[deck] + "}"
    if deck == 1:
        return (" You'll also need the web folder. Your instructor will tell you where to download it. Save it somewhere you can find it, "
                f"then double-click {page} and keep that page open beside your terminal. We'll switch to it for the demonstrations and for every practice part.")
    return f" Open the web folder, double-click {page} and keep it open beside your terminal. We'll switch to it for the demonstrations and for every practice part."


def rewrite(deck, a, n):
    for old, new in MANUAL.get((deck, a), []):
        assert old in n, (deck, a, old)
        n = n.replace(old, new)
    for rx, rep in RULES:
        n = re.sub(rx, rep, n)
    if a == 0:
        n = n.rstrip() + title_cue(deck)
    if (deck, a) in CUES:
        n = n.rstrip() + "\n\n" + CUES[(deck, a)]
    if (deck, a) == (19, 37):
        n = n.rstrip() + OBSERVER
    return n


def main(dry):
    for p in sorted((ROOT / "slides").glob("[0-2][0-9]_*.tex")):
        deck = int(p.name[:2])
        t, ns = notes(p)
        for off, n in reversed(ns):
            a = int(re.match(r"Minutes (\d+) to", n)[1])
            new = rewrite(deck, a, n)
            t = t[:off + 6] + new + t[off + 6 + len(n):]
        t = re.sub(r"\\item Worksheet Part", r"\\item Web page Part", t)
        t = t.replace("worksheet Part", "web page Part").replace("Worksheet Part", "Web page Part")
        if not dry:
            p.write_text(t, encoding="utf8", newline="\n")
    print("done" if not dry else "dry", file=sys.stderr)


if __name__ == "__main__":
    main("--dry" in sys.argv)
