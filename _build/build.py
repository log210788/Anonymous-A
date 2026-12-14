"""Builds Maria's index.html.
Shell (CSS + JS engine) is _build/shell.html; page content from _build/main.html.
Run:  python -I "D:/Documents/Anonymous A/_build/build.py"
To add a lesson: add transcript to LESSONS, rows to CORR, items to QUIZ, a section in main.html.
Private parts of a transcript are removed with REDACT (start, end) time ranges.
"""
import json, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SHELL = HERE / "shell.html"

LESSONS = [
    # (title, file, [(redact_from, redact_to), ...])
    ("Lesson 1 (trial) — 15 December 2026", "12-15-2026.txt", [("09:16", "11:32")]),
]

CORR = [
    ["I had a lot of job", "I had a lot of work", "job = a position; work = what you do (uncountable)"],
    ["I am economist", "I'm an economist", "jobs need a / an"],
    ["Approximate", "Approximately / roughly", "adverb"],
    ["The same for me also", "Same here! / Me too!", ""],
    ["the last 15 years I live in Sweden", "I have lived in Sweden for 15 years", "past → now = present perfect + for"],
    ["the last 15 years I study only Swedish", "for the last 15 years I've only studied Swedish", ""],
    ["a language that I need to my job", "a language I need for my job", ""],
    ["it was the peak that I decided", "that was the moment I decided", ""],
    ["I had some friends at the home", "I had some friends over", "have friends over = invite them home"],
    ["one of these was is Greek but cannot speak Swedish", "one of them is Greek and can't speak Swedish", ""],
    ["we must speak English", "we had to speak English", "past of must = had to"],
    ["I was sure that I will be tired", "I was sure I would be tired", "past → would"],
    ["more every day at 25 minutes than one 60 minutes", "I'd rather have several 25-minute lessons than one 60-minute lesson", ""],
    ["what is where your opinion", "What do you think? / What's your opinion?", ""],
    ["Next relation, I book 50 minutes", "Next lesson, I'll book 50 minutes", "lesson; a decision now → I'll"],
    ["I couldn't take energy from my children", "I got energy from my children", ""],
    ["Mama, why you cannot speak English?", "Mama, why can't you speak English?", "questions: verb before subject"],
    ["my little likes to spell to play football", "my youngest likes playing football", ""],
    ["my big", "my oldest / my eldest", ""],
    ["it's an destination", "it's a destination", "an only before a vowel sound"],
    ["Oh, it's better there", "Oh, is it better there?", "question word order"],
    ["it's not easy to learn new language", "it's not easy to learn a new language", ""],
    ["people can speak better language that for country they live", "people should speak the language of the country they live in", ""],
    ["I don't need every day", "I don't need it every day", ""],
    ["They have in the school", "They learn it at school", ""],
    ["I must I must English also", "So I have to learn English too", ""],
    ["I must see some only in English", "I want to watch some series only in English", "watch TV / series"],
    ["Siri", "series /ˈsɪəriːz/", "Siri is the iPhone assistant!"],
    ["It's like a play", "It's like a game", "a play = theatre"],
    ["It's two difference", "They're two different apps", ""],
]

QUIZ = [
    {"said": "the last 15 years I live in Sweden", "q": "Choose the correct sentence:",
     "opts": ["I have lived in Sweden for 15 years.", "I live in Sweden since 15 years.", "The last 15 years I live in Sweden."],
     "hint": {1: "From the past until now → present perfect, and 'for' with a period.", 2: "Present simple doesn't connect past and now."},
     "why": "have lived + for + a period of time."},
    {"said": "Mama, why you cannot speak English?", "q": "Your son asks:",
     "opts": ["Mama, why can't you speak English?", "Mama, why you can't speak English?", "Mama, why you cannot speak English?"],
     "hint": {1: "In questions the verb comes before the subject: can't you.", 2: "Swap them: why CAN'T YOU…"},
     "why": "Question: verb (can't) + subject (you)."},
    {"said": "we must speak English", "q": "At the dinner, nobody spoke the same language, so we ___ speak English.",
     "opts": ["had to", "must", "have to"],
     "hint": {1: "'must' has no past form → use 'had to'.", 2: "It happened in the past → had to."},
     "why": "The past of must / have to = had to."},
    {"said": "I am economist", "q": "What do you do?",
     "opts": ["I'm an economist.", "I'm economist.", "I'm a economist."],
     "hint": {1: "Jobs need a / an.", 2: "economist starts with a vowel sound → an."},
     "why": "an + vowel sound: an economist."},
    {"said": "I had a lot of job", "q": "December is busy. I have ___",
     "opts": ["a lot of work.", "a lot of job.", "a lot of jobs."],
     "hint": {1: "job = a position. For what you do, say work.", 2: "a lot of jobs = many positions, not what you mean."},
     "why": "work is uncountable: a lot of work."},
    {"said": "Oh, it's better there", "q": "Make it a question:",
     "opts": ["Is it better there?", "It's better there?", "It is better there?"],
     "hint": {1: "Put 'is' before 'it'.", 2: "Put 'is' before 'it'."},
     "why": "Question: Is it…?"},
    {"said": "I was sure that I will be tired", "q": "Yesterday I was sure I ___ be tired tonight.",
     "opts": ["would", "will", "am"],
     "hint": {1: "After a past verb (was sure), will → would.", 2: "We need a future-in-the-past → would."},
     "why": "was sure… → would."},
    {"said": "I had some friends at the home", "q": "Two weeks ago I ___",
     "opts": ["had some friends over.", "had some friends at the home.", "had some friends in home."],
     "hint": {1: "Natural English: to have friends over.", 2: "We say 'at home' or 'had friends over'."},
     "why": "to have friends over = to invite them to your home."},
    {"said": "my little… my big", "q": "I have two children. My ___ is 9 and my ___ is 15.",
     "opts": ["youngest … oldest", "little … big", "smallest … biggest"],
     "hint": {1: "For age: youngest / oldest.", 2: "smallest/biggest = size, not age."},
     "why": "Age: my youngest / my oldest (eldest)."},
    {"said": "I must see some only in English", "q": "I want to ___ a series in English.",
     "opts": ["watch", "see", "look"],
     "hint": {1: "We watch TV, films and series.", 2: "look at a picture; watch a series."},
     "why": "watch TV / a series / a film."},
    {"said": "Siri, Siri", "q": "Friends is a famous TV ___",
     "opts": ["series", "Siri", "serious"],
     "hint": {1: "Siri is the iPhone assistant! 📱", 2: "serious = not funny."},
     "why": "series /ˈsɪəriːz/."},
    {"said": "it's an destination", "q": "Vietnam is ___ destination we'd like to visit.",
     "opts": ["a", "an", "—"],
     "hint": {1: "destination starts with a consonant sound → a.", 2: "Singular countable nouns need a / an."},
     "why": "a + consonant sound."},
    {"said": "It's like a play", "q": "The flashcard app is like a ___",
     "opts": ["game", "play", "playing"],
     "hint": {1: "a play = theatre 🎭", 2: "Use the noun: a game."},
     "why": "a game."},
    {"said": "it's not easy to learn new language", "q": "It's not easy to learn ___",
     "opts": ["a new language.", "new language.", "the new language."],
     "hint": {1: "language is countable → a new language.", 2: "We mean any language → a."},
     "why": "a + singular countable noun."},
    {"said": "Next relation, I book 50 minutes", "q": "You decide now:",
     "opts": ["Next lesson, I'll book 50 minutes.", "Next relation, I book 50 minutes.", "Next lesson, I booking 50 minutes."],
     "hint": {1: "relation = connection between people. Here: lesson. And a decision now → I'll.", 2: "A decision now → I'll + verb."},
     "why": "lesson + I'll (a decision made now)."},
]

REDACT_NOTE = "(A personal part of the conversation is not included here.)"
HEAD = re.compile(r"^(\S[^|]*?)\s*\|\s*(\d\d:\d\d)\s*$")


def parse(path, redact):
    lines = path.read_text(encoding="utf-8-sig").splitlines()
    meta = ""
    if lines and lines[0].startswith("#"):
        m = re.search(r"Duration:\s*([\d.]+) min", lines[0])
        meta = f"{round(float(m.group(1)))} min" if m else ""
        lines = lines[1:]
    turns, cur = [], None
    for ln in lines:
        h = HEAD.match(ln.strip())
        if h:
            who = "Lewis" if h.group(1).strip() in ("Louis", "Lewis", "Speaker 1") else "Maria"
            cur = {"who": who, "time": h.group(2), "text": ""}
            turns.append(cur)
        elif cur is not None and ln.strip():
            cur["text"] = (cur["text"] + " " + ln.strip()).strip()
    out, noted = [], set()
    for t in turns:
        hit = next((r for r in redact if r[0] <= t["time"] <= r[1]), None)
        if hit:
            if hit not in noted:
                out.append({"who": "—", "time": f"{hit[0]}–{hit[1]}", "text": REDACT_NOTE})
                noted.add(hit)
            continue
        if t["text"]:
            out.append(t)
    return meta, out


def main():
    tx = []
    for title, f, red in LESSONS:
        meta, turns = parse(ROOT / "transcripts" / f, red)
        tx.append({"title": title, "meta": meta, "turns": turns})
    shell = SHELL.read_text(encoding="utf-8")
    start, end = shell.index("<header>"), shell.index("</main>") + len("</main>")
    html = shell[:start] + (HERE / "main.html").read_text(encoding="utf-8").strip() + shell[end:]
    html = html.replace("<title>Nuria's English Notes</title>", "<title>Maria's English Notes</title>")
    html = html.replace(".who.N{color:var(--accent)}", ".who.N,.who.M{color:var(--accent)}")
    html = (html.replace("__CORR__", json.dumps(CORR, ensure_ascii=False))
                .replace("__QUIZ__", json.dumps(QUIZ, ensure_ascii=False))
                .replace("__TX__", json.dumps(tx, ensure_ascii=False).replace("</", "<\\/")))
    assert "Nuria" not in html, "Nuria's content leaked into Maria's page"
    (ROOT / "index.html").write_text(html, encoding="utf-8")
    print("index.html:", len(html), "bytes;", sum(len(t["turns"]) for t in tx), "turns")


if __name__ == "__main__":
    main()
