"""Builds Maria's Sanctuary page (index.html) from the shared Preply template.

Template: D:/Documents/Tony b/template/index_template.html  (rules: TEMPLATE_INSTRUCTIONS_FOR_AI.md / GEMINI.md)
Run:      python -I "D:/Documents/Anonymous A/_build/build.py"

Deliberate bends of the template rules for Maria:
  * vocabulary is A2–C1 (she is ~A2/B1), not only B2–C2
  * L1 line shows Greek AND Swedish
  * 12 gentle polishes and 10 quiz questions instead of 6/6
  * a private (health) part of the conversation is REDACTED, not shown in full
  * extra "Next lesson, homework & flashcards" card in the Practice tab
"""
import json, re, html as htmllib
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
TEMPLATE = ROOT.parent / "Tony b" / "template" / "index_template.html"
LOCAL_COPY = HERE / "index_template.html"   # copy kept with the build

TRANSCRIPT = ROOT / "transcripts" / "12-15-2026.txt"
REDACT = [("09:16", "11:32")]
REDACT_TEXT = "(A personal part of our conversation is not included here.)"
TEACHER, STUDENT = "Louie", "Maria"
OUTFILE = "lesson-01.html"
CONFIG = {
    "lessonNumber": "Lesson 01", "lessonDate": "15 December 2026",
    "lessonSubtitle": "First Lesson (Trial) • Getting to Know You",
    "heroHeadingHtml": 'Welcome, Maria — Your <span class="text-autumn-700 italic font-semibold">Peaceful Sanctuary</span> for English',
    "heroIntroText": "Here is your tidy transcript from our first lesson, with timestamps. Hover over (or tap) a highlighted word to see its meaning, level and pronunciation, plus the word in Greek and Swedish. The note-taker's hearing mistakes are fixed for you.",
    "spotlight": "immersed",
}
FLASHCARDS = ['immersed','destination','affordable','series','recommend','flashcards','remind','youngest','oldest','motivation','economist','wrap-up']
# Lesson links shown at the top of every lesson page: (label, file)
LESSONS = [("Lesson 1 · 15 Dec", "lesson-01.html"), ("Lesson 2 · 19 Dec", "index.html")]

CHAPTERS = [
    ("00:00", "Chapter I • Hello & a Busy December"),
    ("02:02", "Chapter II • Why English, and Why Now?"),
    ("04:03", "Chapter III • How Our Lessons Work"),
    ("08:09", "Chapter IV • Your Year & Your Family"),
    ("13:34", "Chapter V • Vietnam, Oxford & Immersion"),
    ("19:37", "Chapter VI • Series, Flashcards & Spaced Repetition"),
]

# Smooth ASR speaker splits (Rule 2 of transcript cleaning): (time, raw speaker) -> text ; None = drop
OVERRIDES = {
    ("00:42", "Louis"): "You're wrapping up the year. You're wrapping up the year. Finishing up budgets, getting them ready for next year.",
    ("00:48", "Maria"): "Exactly, yes, yes, yes. So a little more work.",
    ("04:03", "Louis"): "Okay, okay, oh, okay, no problem at all. So let's begin now. I see you have a pen in your hand. Now, because we have 25 minutes, I will show you how a lesson works, okay? There's one important thing: the notes, what we look at afterwards. So I will just grab them right now. Okay, here we go. So…",
    ("04:36", "Maria"): "I believe that I must… yesterday I was not sure if I take a lesson of 60 minutes or 25, but I decide 25 because I was sure that I will be tired tonight. I decide to have more, for example every day 25 minutes, than one 60 minutes but one lesson in the week. I believe… what is where your opinion? In my opinion, I think that maybe it's better more times in the week, and so… I don't know.",
    ("05:35", "Louis"): "Yeah, I think, to be honest, I think 50 minutes is better because of the conversation part, so we can…",
    ("05:47", "Maria"): "Okay — next lesson.",
    ("05:49", "Louis"): "So, what we have here is the notes. You can do your own notes, but at the end of every lesson you get the transcript from me.",
    ("06:06", "Maria"): "How can I find it?",
    ("06:25", "Louis"): "Simple. And I update it. On the website you can see all the lessons and what was said, when, by who, and explanations of the words. So even if you don't write something down, you will still get it. You don't have to worry. It's not recording — there's no audio file. It's just writing it down, okay?",
    ("07:12", "Maria"): "Okay. I don't need to write everything down.",
    ("07:17", "Maria"): "I did that… you can still…",
    ("07:19", "Louis"): "You still can, obviously, but no, it's not necessary.",
    ("07:22", "Maria"): None,
    ("14:27", "Maria"): "It's the name of a town?",
    ("14:48", "Maria"): "But where are you from?",
    ("14:51", "Louis"): "I'm from Oxford, England.",
    ("21:27", "Maria"): "What's the name of the app?",
    ("21:30", "Louis"): "I'm glad you asked. It's called Anki. Anki.",
    ("21:38", "Maria"): "Anki is the app?",
    ("22:08", "Maria"): None,
    ("23:37", "Maria"): "It will help me with my English?",
    ("23:41", "Louis"): "Yes, yes. To improve your English.",
    ("23:41", "Maria"): None,
    ("25:04", "Maria"): "Thank you very much. Thank you. I believe we'll see you tomorrow or the day after.",
    ("25:11", "Louis"): "Yes, at your convenience. At your convenience. Yes, thank you.",
    ("25:14", "Maria"): "Thank you very much. Bye-bye. Goodbye.",
}

# Note-taker (ASR) fixes: (raw text, actual, time, speaker, note)
ASR = [
    ("Mucho que I am", "Not much… I am", "00:17", STUDENT, "The note-taker turned the start of your answer into Spanish!"),
    ("Do you have a trans,", "Do you have a… (I can hear something)", "01:15", TEACHER, "Louie stopped mid-word because of background noise."),
    ("Next relation, next relation", "Next lesson, next lesson", "08:02", STUDENT, "You said 'lesson'. The note-taker heard 'relation'."),
    ("Hoyan", "Hoi An", "13:54", TEACHER, "The note-taker heard the Vietnamese town 'Hoi An' as 'Hoyan'."),
    ("Amen, thank you", "Ah, thank you", "14:40", STUDENT, "You said 'Ah', not 'Amen'! 😄"),
    ("book Lation", "book a lesson", "23:48", STUDENT, "Another 'lesson' the note-taker misheard, this time as 'Lation'."),
]

# key, word, ipa, pos, level, cat, definition, greek, swedish, patterns
VOCAB = [
    ("wrap-up", "wrap up (the year)", "/ræp ˈʌp/", "phrasal verb", "B2", "work", "To finish something completely, e.g. close all the budgets at the end of the year.", "κλείνω / ολοκληρώνω", "avsluta / runda av", ["wrapping things up", "wrapping up", "wrap up"]),
    ("economist", "economist", "/ɪˈkɒn.ə.mɪst/", "noun", "B1", "work", "A person whose job is to study money, budgets and the economy. Remember: I'm AN economist.", "οικονομολόγος", "ekonom", ["economist"]),
    ("budget", "budget", "/ˈbʌdʒ.ɪt/", "noun", "B1", "work", "A plan of how much money you can spend.", "προϋπολογισμός", "budget", ["budgets"]),
    ("approximately", "approximately", "/əˈprɒk.sɪ.mət.li/", "adverb", "B1", "everyday", "Not exactly, but close. Also: about, roughly.", "περίπου", "ungefär", ["approximately"]),
    ("in-the-background", "in the background", "/ɪn ðə ˈbæk.ɡraʊnd/", "phrase", "B1", "everyday", "Behind the main sound or picture; not the main thing.", "στο βάθος", "i bakgrunden", ["in the background"]),
    ("noise-cancelling", "noise cancelling", "/ˈnɔɪz ˌkæn.səl.ɪŋ/", "noun", "B2", "everyday", "Technology in headphones that removes background noise.", "ακύρωση θορύβου", "brusreducering", ["noise cancelling"]),
    ("in-your-own-words", "in your own words", "/ɪn jɔːr əʊn wɜːdz/", "phrase", "B1", "phrases", "Say it your way, not by repeating someone else.", "με τα δικά σου λόγια", "med egna ord", ["in your own words"]),
    ("achieve", "achieve", "/əˈtʃiːv/", "verb", "B1", "learning", "To reach a goal after effort.", "πετυχαίνω", "uppnå", ["achieve"]),
    ("peak", "peak", "/piːk/", "noun", "B2", "everyday", "The highest point. For a decision, say: 'that was the moment I decided'.", "κορύφωση", "topp / höjdpunkt", ["peak"]),
    ("international-language", "international language", "/ˌɪn.təˈnæʃ.ən.əl ˈlæŋ.ɡwɪdʒ/", "noun phrase", "B1", "learning", "A language that people from many countries use together.", "διεθνής γλώσσα", "internationellt språk", ["international language"]),
    ("grab", "grab", "/ɡræb/", "verb", "B1", "everyday", "(informal) To take or get something quickly.", "πιάνω / παίρνω γρήγορα", "ta / hämta snabbt", ["grab"]),
    ("to-be-honest", "to be honest", "/tə bi ˈɒn.ɪst/", "phrase", "B1", "phrases", "Used before saying what you really think.", "για να είμαι ειλικρινής", "ärligt talat", ["to be honest"]),
    ("transcript", "transcript", "/ˈtræn.skrɪpt/", "noun", "B2", "learning", "A written copy of everything that was said.", "απομαγνητοφώνηση", "transkription / utskrift", ["transcript"]),
    ("portal", "portal", "/ˈpɔː.təl/", "noun", "B2", "learning", "A website that is your one entrance to everything, like this page!", "πύλη (ιστότοπος)", "portal", ["portal"]),
    ("structure", "structure", "/ˈstrʌk.tʃə/", "noun", "B1", "learning", "An organised plan: grammar, listening, exercises.", "δομή", "struktur", ["structure"]),
    ("practise", "practise", "/ˈpræk.tɪs/", "verb", "B1", "learning", "To do something again and again to get better. (UK: practise = verb, practice = noun.)", "εξασκούμαι", "öva", ["practice"]),
    ("useful", "useful", "/ˈjuːs.fəl/", "adjective", "A2", "everyday", "Helping you to do something.", "χρήσιμος", "användbar", ["useful"]),
    ("helpful", "helpful", "/ˈhelp.fəl/", "adjective", "A2", "everyday", "Giving help. People can be helpful too.", "βοηθητικός", "hjälpsam", ["helpful"]),
    ("motivation", "motivation", "/ˌməʊ.tɪˈveɪ.ʃən/", "noun", "B1", "family", "The reason or energy that makes you want to do something.", "κίνητρο", "motivation", ["motivation"]),
    ("youngest", "youngest", "/ˈjʌŋ.ɡɪst/", "adjective", "A2", "family", "The child who is the least old: my youngest (son).", "ο μικρότερος", "yngst", ["youngest"]),
    ("oldest", "oldest / eldest", "/ˈəʊl.dɪst/", "adjective", "A2", "family", "The child who is the most old: my oldest / my eldest.", "ο μεγαλύτερος", "äldst", ["oldest"]),
    ("interests", "interests", "/ˈɪn.trəsts/", "noun", "A2", "family", "Things you like doing or learning about.", "ενδιαφέροντα", "intressen", ["interests"]),
    ("martial-arts", "Muay Thai / jiu-jitsu", "/ˌmuː.aɪ ˈtaɪ/", "noun", "B1", "family", "Martial arts: fighting sports from Thailand and Japan/Brazil.", "πολεμικές τέχνες", "kampsport", ["Muay Thai"]),
    ("destination", "destination", "/ˌdes.tɪˈneɪ.ʃən/", "noun", "B1", "travel", "The place you are travelling to. Say: A destination.", "προορισμός", "resmål", ["destination"]),
    ("affordable", "affordable", "/əˈfɔː.də.bəl/", "adjective", "B2", "travel", "Not expensive; you have enough money for it.", "οικονομικά προσιτός", "prisvärd", ["affordable"]),
    ("historic-buildings", "historic buildings", "/hɪˈstɒr.ɪk ˈbɪl.dɪŋz/", "noun phrase", "B1", "work", "Very old, important buildings.", "ιστορικά κτίρια", "historiska byggnader", ["historic buildings"]),
    ("rebuild", "rebuild", "/ˌriːˈbɪld/", "verb", "B1", "work", "To build something again.", "ξαναχτίζω", "återuppbygga", ["rebuild"]),
    ("resort", "resort", "/rɪˈzɔːt/", "noun", "B1", "travel", "A place with hotels where people go on holiday.", "θέρετρο", "semesterort / resort", ["resort"]),
    ("huge", "huge", "/hjuːdʒ/", "adjective", "B1", "everyday", "Very, very big.", "τεράστιος", "enorm", ["huge"]),
    ("exploding", "exploding (economy)", "/ɪkˈspləʊ.dɪŋ/", "verb", "B2", "work", "Here: growing very fast. 'The economy is exploding.'", "εκτοξεύεται", "exploderar / växer snabbt", ["exploding"]),
    ("immersed", "immersed", "/ɪˈmɜːst/", "adjective", "C1", "learning", "Completely inside a language or culture, like a swimmer in water.", "βυθισμένος (σε)", "fördjupad i / nedsänkt", ["immersed"]),
    ("series", "series", "/ˈsɪə.riːz/", "noun", "B1", "learning", "A TV show with many episodes. (Not 'Siri', the iPhone assistant!)", "(τηλεοπτική) σειρά", "tv-serie", ["series"]),
    ("recommend", "recommend", "/ˌrek.əˈmend/", "verb", "B1", "learning", "To say something is good and someone should try it.", "προτείνω / συστήνω", "rekommendera", ["recommend"]),
    ("flashcards", "flashcards", "/ˈflæʃ.kɑːdz/", "noun", "B1", "learning", "Small cards: a word on the front, the meaning on the back.", "κάρτες μνήμης", "minneskort / flashcards", ["flashcards", "flashcard"]),
    ("remind", "remind", "/rɪˈmaɪnd/", "verb", "B1", "learning", "To help someone remember.", "υπενθυμίζω", "påminna", ["remind"]),
    ("interval-learning", "interval learning", "/ˈɪn.tə.vəl ˈlɜː.nɪŋ/", "noun", "B2", "learning", "Spaced repetition: you see a word again after longer and longer gaps.", "επανάληψη σε διαστήματα", "repetition med intervall", ["interval learning", "Interval"]),
    ("glad-you-asked", "I'm glad you asked", "/aɪm ɡlæd ju ˈɑːskt/", "phrase", "B1", "phrases", "A friendly way to say 'good question!'", "χαίρομαι που ρώτησες", "bra att du frågar", ["glad you asked"]),
    ("absolutely", "absolutely", "/ˌæb.səˈluːt.li/", "adverb", "B1", "phrases", "Completely; also a strong 'yes!'", "απολύτως", "absolut", ["Absolutely"]),
    ("at-your-convenience", "at your convenience", "/ət jɔː kənˈviː.ni.əns/", "phrase", "C1", "phrases", "Whenever is good for you.", "όποτε σας βολεύει", "när det passar dig", ["at your convenience"]),
]

STRENGTHS = [
    {"time": "02:34", "phrase": "\"I decide… I decided to improve my English.\"", "note": "You corrected yourself into the past simple, mid-sentence. That's exactly the habit we want!"},
    {"time": "02:34", "phrase": "\"English I like. Swedish I don't like, but I need.\"", "note": "Short, strong and full of personality. A great way to make a point."},
    {"time": "02:34", "phrase": "\"I understood 80% … but I didn't speak. So I decided: I must begin.\"", "note": "You told a real story in the past (understood, didn't speak, decided). That's the hardest skill!"},
    {"time": "12:55", "phrase": "\"Both has… both have.\"", "note": "Another self-correction: 'both' goes with 'have'. Well spotted."},
    {"time": "20:08", "phrase": "\"If you have something to recommend…\"", "note": "A perfect, polite sentence. Louie even said: 'You're correct!'"},
    {"time": "21:27", "phrase": "\"What's the name of the app?\"", "note": "A perfect question with the right word order. More of these, please!"},
]

POLISHES = [
    {"time": "02:34", "topic": "Life until now: present perfect + for", "said": "The last 15 years I live in Sweden.", "natural": "I have lived in Sweden for 15 years.", "why": "Past until now → have + past participle + for. Swedish works the same way: 'Jag har bott här i 15 år.'"},
    {"time": "02:34", "topic": "The past of 'must'", "said": "So we must speak English.", "natural": "So we had to speak English.", "why": "'Must' has no past form, so we use 'had to'."},
    {"time": "11:53", "topic": "Question word order", "said": "Mama, why you cannot speak English?", "natural": "Mama, why can't you speak English?", "why": "In questions the verb comes before the subject, just like Swedish: 'Varför kan du inte…?'"},
    {"time": "14:53", "topic": "Yes/no questions", "said": "Oh, it's better there?", "natural": "Oh, is it better there?", "why": "Swap 'it' and 'is' to make a question."},
    {"time": "00:17", "topic": "Work vs job", "said": "I had a lot of job. I am economist.", "natural": "I had a lot of work. I'm an economist.", "why": "'Work' is uncountable (a lot of work). Jobs need a/an: an economist."},
    {"time": "04:36", "topic": "Future in the past", "said": "I was sure that I will be tired.", "natural": "I was sure I would be tired.", "why": "After a past verb (was sure), 'will' becomes 'would'."},
    {"time": "02:34", "topic": "Inviting people home", "said": "I had some friends at the home.", "natural": "I had some friends over.", "why": "'To have friends over' means to invite them to your home."},
    {"time": "12:30", "topic": "Talking about your children", "said": "My little… my big…", "natural": "My youngest… my oldest (eldest)…", "why": "For age we use youngest / oldest, not little / big."},
    {"time": "19:44", "topic": "Watch, not see", "said": "I must see some only in English.", "natural": "I want to watch some series only in English.", "why": "We watch TV, films and series."},
    {"time": "16:26", "topic": "Articles: a / an", "said": "It's not easy to learn new language. It's an destination.", "natural": "It's not easy to learn a new language. It's a destination.", "why": "One countable thing needs a/an. 'An' only goes before a vowel sound."},
    {"time": "17:07", "topic": "Don't forget 'it'", "said": "English is international language, but I don't need every day.", "natural": "English is an international language, but I don't need it every day.", "why": "'Need' needs an object: need IT."},
    {"time": "24:48", "topic": "Different things", "said": "It's two difference. Anki and Flash.", "natural": "They're two different apps: Anki and Flashy.", "why": "'Different' is the adjective; two things → 'they are'."},
]

PLACES = [
    {"meta": "13:34 – 14:42", "badge": "Family Travel", "title": "1. Hoi An, Vietnam",
     "desc": "An old trading town near Da Nang in central Vietnam: lanterns at night, tailors, amazing food and beaches nearby. Louie says it's the perfect family destination, and very affordable.",
     "quote": "\"Hoi An is the perfect place to take a family: the food, the beaches, the little town.\"", "tags": ["destination", "affordable"]},
    {"meta": "16:42 – 18:35", "badge": "Living Between Languages", "title": "2. Greek, Swedish… and English",
     "desc": "Swedish is easy to practise because you're immersed in it every day. English needs a plan, because nobody around you speaks it. Your children speak four languages!",
     "quote": "\"You're immersed in Swedish. You live there. You work in Swedish.\"", "tags": ["immersed", "international-language"]},
    {"meta": "19:37 – 20:25", "badge": "Series", "title": "3. Friends (the TV series)",
     "desc": "Phoebe, Rachel, Ross, Joey, Chandler and Monica: short, funny episodes full of everyday English. Watch one a day with English subtitles.",
     "quote": "\"Friends is a good place to start… if you enjoy Friends, I recommend that.\"", "tags": ["series", "recommend"]},
    {"meta": "20:25 – 25:04", "badge": "Study Method", "title": "4. Flashcards & Spaced Repetition",
     "desc": "Wrong answer → the app asks again tomorrow. Right → in 3 days, then a week, then later. Anki is the classic (paid on iPhone); Louie will send a free iPhone alternative.",
     "quote": "\"It remembers if you got it right… so it will remind you.\"", "tags": ["flashcards", "interval-learning"]},
]

QUIZ = [
    {"q": "1. \"How long have you lived in Sweden?\" — \"I ______ in Sweden for 15 years.\"", "options": ["have lived", "live", "am living"], "correct": 0, "explain": "Past until now → present perfect + for."},
    {"q": "2. At the dinner nobody spoke the same language, so we ______ speak English.", "options": ["had to", "must", "have"], "correct": 0, "explain": "The past of must = had to."},
    {"q": "3. Your son asks: \"Mama, why ______ speak English?\"", "options": ["can't you", "you can't", "you cannot"], "correct": 0, "explain": "Question: verb before subject."},
    {"q": "4. December is busy. I have a lot of ______.", "options": ["work", "job", "jobs"], "correct": 0, "explain": "Work is uncountable."},
    {"q": "5. I'm ______ economist.", "options": ["an", "a", "—"], "correct": 0, "explain": "an + vowel sound."},
    {"q": "6. My ______ is 9 and my oldest is 15.", "options": ["youngest", "littlest", "smallest"], "correct": 0, "explain": "Age: youngest / oldest."},
    {"q": "7. Friends is a famous TV ______.", "options": ["series", "Siri", "serious"], "correct": 0, "explain": "series /ˈsɪə.riːz/. Siri is on your iPhone!"},
    {"q": "8. You live in Sweden, so you're ______ in Swedish every day.", "options": ["immersed", "exploding", "affordable"], "correct": 0, "explain": "Immersed = completely inside a language."},
    {"q": "9. Hoi An is not expensive. It's very ______.", "options": ["affordable", "huge", "useful"], "correct": 0, "explain": "Affordable = you have enough money for it."},
    {"q": "10. Book your next lesson ______: whenever is good for you.", "options": ["at your convenience", "in the background", "to be honest"], "correct": 0, "explain": "At your convenience = whenever it suits you."},
]

EXTRA_PRACTICE_CARD = """
      <div class="sanctuary-card rounded-3xl p-6 sm:p-8 space-y-4">
        <h3 class="font-serif text-2xl font-bold text-slatewarm-900">Next Lesson, Homework &amp; Your Flashcards</h3>
        <div class="grid grid-cols-1 md:grid-cols-3 gap-4 text-sm text-stone-700 leading-relaxed">
          <div class="sanctuary-subcard rounded-2xl p-4"><p class="font-semibold text-sage-800 mb-1">📅 Next lesson (50 min)</p>
            <p>1. Your dinner story again, in the past.<br>2. <b>I have lived… for…</b> (present perfect).<br>3. You interview Louie: real questions!<br>4. A short <i>Friends</i> clip.</p></div>
          <div class="sanctuary-subcard rounded-2xl p-4"><p class="font-semibold text-sage-800 mb-1">🏠 Homework</p>
            <p>1. Write 3 sentences: <b>I have … for …</b><br>2. Tell the dinner story out loud for 1 minute.<br>3. Watch one episode of <i>Friends</i> and note 5 new words.</p></div>
          <div class="sanctuary-subcard rounded-2xl p-4"><p class="font-semibold text-sage-800 mb-1">🃏 Flashcards to download</p>
            <p>24 cards from this lesson, ready for your flashcard app:<br><a class="font-semibold text-autumn-700 underline" href="notes/flashcards.csv" download>Download flashcards.csv</a></p></div>
        </div>
      </div>
"""


def parse_transcript():
    lines = TRANSCRIPT.read_text(encoding="utf-8-sig").splitlines()[1:]
    turns, cur = [], None
    for ln in lines:
        m = re.match(r"^(\S[^|]*?)\s*\|\s*(\d\d:\d\d)\s*$", ln.strip())
        if m:
            cur = [m.group(1).strip(), m.group(2), ""]
            turns.append(cur)
        elif cur and ln.strip():
            cur[2] = (cur[2] + " " + ln.strip()).strip()
    out, redacted = [], set()
    for spk, t, txt in turns:
        if (t, spk) in OVERRIDES:
            if OVERRIDES[(t, spk)] is None:
                continue
            txt = OVERRIDES[(t, spk)]
        r = next((r for r in REDACT if r[0] <= t <= r[1]), None)
        if r:
            if r not in redacted:
                redacted.add(r)
                out.append({"speaker": "Note", "time": r[0], "text": REDACT_TEXT})
            continue
        out.append({"speaker": TEACHER if spk in ("Louis", "Lewis") else STUDENT, "time": t, "text": txt})
    return out


def esc(s):
    return htmllib.escape(s, quote=False)


def build():
    turns = parse_transcript()
    vocab = {k: dict(word=w, ipa=i, pos=p, level=l, cat=c, def_=d, gr=g, sv=s, pats=pats)
             for k, w, i, p, l, c, d, g, s, pats in VOCAB}
    fixes_used = set()
    for n, t in enumerate(turns, 1):
        t["id"] = f"turn-{n}"
        h = esc(t["text"])
        # Rule 10 phase 1: hide ASR fixes behind tokens
        tokens = {}
        for j, (raw, actual, *_r) in enumerate(ASR):
            if raw in h:
                tok = f"@@FIX{j}@@"
                h = h.replace(raw, tok)
                tokens[tok] = (actual, raw)
                fixes_used.add(j)
        # phase 2: vocabulary wrapping (first occurrence per turn, never inside an existing tag)
        for key, it in vocab.items():
            for pat in sorted(it["pats"], key=len, reverse=True):
                rx = re.compile(r"(?<![\w-])(" + re.escape(pat) + r")(?![\w])", re.I)
                m = next((m for m in rx.finditer(h)
                          if h.rfind("<", 0, m.start()) <= h.rfind(">", 0, m.start())), None)
                if not m:
                    continue
                h = h[:m.start()] + f'<span class="vocab-mark" data-vkey="{key}" onclick="inspectVocab(\'{key}\')">{m.group(1)}</span>' + h[m.end():]
                if "time" not in it:
                    it["time"], it["turnId"] = t["time"], t["id"]
                    plain = htmllib.unescape(re.sub(r"<[^>]+>|@@FIX\d+@@", "", h))
                    i = plain.lower().find(pat.lower())
                    snippet = plain[max(0, i - 60): i + len(pat) + 60].strip()
                    it["quote"] = f"{t['speaker']} ({t['time']}): \"…{snippet}…\""
                break
        # phase 3: expand tokens
        for tok, (actual, raw) in tokens.items():
            pill = (f'<span class="asr-fix-pill" title="Note-taker misheard \'{esc(actual)}\' as \'{esc(raw)}\'">✨ Fixed: '
                    f'"{esc(actual)}" <span class="text-stone-400">(note-taker wrote: "{esc(raw)}")</span></span>')
            h = h.replace(tok, f"{esc(actual)} {pill}")
        t["html"] = h
    for k in [k for k, it in vocab.items() if "time" not in it]:
        print("WARNING: vocab not found in transcript, dropped:", k)
        vocab.pop(k)
    for start, title in CHAPTERS:
        first = next(t for t in turns if t["time"] >= start)
        first["chapterId"], first["chapterTitle"] = "chap-" + start.replace(":", ""), title

    vocab_db = {k: {"word": it["word"], "ipa": it["ipa"], "pos": it["pos"], "level": it["level"], "time": it["time"],
                    "turnId": it["turnId"], "cat": it["cat"], "def": it["def_"], "quote": it["quote"],
                    "l1": f"🇬🇷 {it['gr']}  ·  🇸🇪 {it['sv']}"} for k, it in vocab.items()}
    turn_js = [{k: t[k] for k in ("id", "chapterId", "chapterTitle", "speaker", "time", "html") if k in t} for t in turns]
    asr_js = [{"time": a[2], "speaker": a[3], "wrong": a[0], "right": a[1], "note": a[4]} for j, a in enumerate(ASR) if j in fixes_used]
    J = lambda o: json.dumps(o, ensure_ascii=False, indent=1).replace("</", "<\\/")

    config = {
        "studentName": STUDENT, "lessonNumber": CONFIG["lessonNumber"], "lessonDate": CONFIG["lessonDate"],
        "lessonSubtitle": CONFIG["lessonSubtitle"],
        "l1FlagAndLabel": "🇬🇷 Ελληνικά · 🇸🇪 Svenska:",
        "heroHeadingHtml": CONFIG["heroHeadingHtml"],
        "heroIntroText": CONFIG["heroIntroText"],
        "defaultSpotlightKey": CONFIG["spotlight"] if CONFIG["spotlight"] in vocab_db else next(iter(vocab_db)),
    }
    data_block = f"""const LESSON_CONFIG = {J(config)};

    const VOCAB_DB = {J(vocab_db)};

    // Rule 2: defensive helpers
    function v(key, displayWord) {{
      const item = (typeof VOCAB_DB !== 'undefined' && VOCAB_DB[key]) ? VOCAB_DB[key] : null;
      const label = displayWord || (item ? item.word : key);
      return '<span class="vocab-mark" data-vkey="' + key + '" onclick="inspectVocab(\\'' + key + '\\')">' + label + '</span>';
    }}
    function fixBadge(corrected, rawMistake) {{
      return '<span class="asr-fix-pill">✨ Fixed: "' + corrected + '" <span class="text-stone-400">(note-taker wrote: "' + rawMistake + '")</span></span>';
    }}

    const TRANSCRIPT_TURNS = {J(turn_js)};

    const STUDENT_STRENGTHS = {J(STRENGTHS)};

    const GENTLE_POLISHES = {J(POLISHES)};

    const ASR_FIXES = {J(asr_js)};

    const CULTURAL_PLACES = {J(PLACES)};

    const FLASHCARD_KEYS = {J(FLASHCARDS)}.filter(k => VOCAB_DB[k]);
    const QUIZ_QUESTIONS = {J(QUIZ)};

    """
    src = TEMPLATE if TEMPLATE.exists() else LOCAL_COPY
    tpl = src.read_text(encoding="utf-8")
    if src == TEMPLATE:
        LOCAL_COPY.write_text(tpl, encoding="utf-8")
    a = tpl.index("const LESSON_CONFIG = {")
    b = tpl.index("// =========================================================================\n    // CORE APPLICATION ENGINE")
    out = tpl[:a] + data_block + tpl[b:]
    # Rules 5 & 6: guarded libraries + isolated render boundaries
    s = out.index("window.addEventListener('DOMContentLoaded', () => {\n      initHeaderAndHero();")
    e = out.index("});", s) + 3
    out = out[:s] + """function safeRender(name, fn) { try { fn(); } catch (err) { console.error('Error rendering ' + name, err); } }
    window.addEventListener('DOMContentLoaded', () => {
      safeRender('Header', initHeaderAndHero);
      safeRender('Transcript', renderTranscript);
      safeRender('Vocabulary', renderVocabGrid);
      safeRender('Fixes & Places', renderFixesAndPlaces);
      safeRender('Flashcards', renderFlashcard);
      safeRender('Quiz', renderQuiz);
      safeRender('Spotlight', () => { if (LESSON_CONFIG.defaultSpotlightKey) inspectVocab(LESSON_CONFIG.defaultSpotlightKey); });
      safeRender('Leaves', () => { rebuildLeaves(); animateLeaves(); });
      safeRender('Icons', () => { if (typeof lucide !== 'undefined' && lucide.createIcons) lucide.createIcons(); });
    });""" + out[e:]
    out = out.replace("      lucide.createIcons();\n      initVocabTooltips();",
                      "      if (typeof lucide !== 'undefined' && lucide.createIcons) lucide.createIcons();\n      if (typeof tippy === 'function') initVocabTooltips();")
    out = out.replace("if (typeof lucide !== 'undefined' && lucide.createIcons) lucide.createIcons();", "@@LUC@@")
    out = out.replace("lucide.createIcons();", "if (typeof lucide !== 'undefined' && lucide.createIcons) lucide.createIcons();")
    out = out.replace("@@LUC@@", "if (typeof lucide !== 'undefined' && lucide.createIcons) lucide.createIcons();")
    p = out.index('id="tab-panel-practice"')
    end = out.index("</section>", p)
    out = out[:end] + EXTRA_PRACTICE_CARD + "    " + out[end:]
    nav = "".join(
        (f'<span style="background:#8a5a2b;color:#fff;padding:4px 12px;border-radius:99px;font-weight:600">{esc(lab)}</span>' if f == OUTFILE
         else f'<a href="{f}" style="background:#f1e9da;color:#5b4a36;padding:4px 12px;border-radius:99px;text-decoration:none;font-weight:600">{esc(lab)}</a>')
        for lab, f in LESSONS)
    bar = (f'\n  <nav class="no-print" aria-label="Your lessons" style="display:flex;flex-wrap:wrap;gap:8px;justify-content:center;'
           f'padding:8px 12px;background:#fbf9f5;border-bottom:1px solid #e6decb;font:14px system-ui,sans-serif">'
           f'<span style="color:#6b645b;padding:4px 4px">📚 Your lessons:</span>{nav}</nav>')
    bi = out.index(">", out.index("<body")) + 1
    out = out[:bi] + bar + out[bi:]
    (ROOT / OUTFILE).write_text(out, encoding="utf-8")

    # Rule 7: pre-flight checks
    assert not [x for x in ("â€", "ðŸ", "Ã¤") if x in out], "mojibake"
    keys = set(re.findall(r'data-vkey=\\?"([\w-]+)', out)) - {"${key}"}
    assert keys <= set(vocab_db), keys - set(vocab_db)
    assert all(x in out for x in ("</html>", "</body>", "</script>"))
    assert "cancer" not in out.lower() and "psychics" not in out.lower()
    print(f"OK: {len(turn_js)} turns, {len(vocab_db)} vocab, {len(asr_js)} ASR fixes, {len(out)} bytes")


if __name__ == "__main__":
    build()
