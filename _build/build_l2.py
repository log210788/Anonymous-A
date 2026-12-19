"""Lesson 2 (19 Dec 2026) page for Maria -> index.html (the newest lesson is always index.html).

Reuses the engine in build.py and only swaps the lesson data.
Run: python -I "D:/Documents/Anonymous A/_build/build_l2.py"   (run build.py too, for lesson-01.html)
Privacy: a health remark at 48:00 is REDACTED, and an 18:38 line is smoothed, so nothing medical is published.
"""
import csv, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import build as B

B.OUTFILE = "index.html"
B.TRANSCRIPT = B.ROOT / "transcripts" / "12-19-2026.txt"
B.TEACHER = "Lewis"
B.REDACT = [("48:00", "48:00")]
B.REDACT_TEXT = "(A personal part of our conversation is not included here.)"

B.CONFIG = {
    "lessonNumber": "Lesson 02", "lessonDate": "19 December 2026",
    "lessonSubtitle": "Closing the Budget, China & Jeopardy!",
    "heroHeadingHtml": 'Welcome back, Maria — Lesson 2 in your <span class="text-autumn-700 italic font-semibold">Peaceful Sanctuary</span>',
    "heroIntroText": "Here is the transcript of our second lesson: the year-end budget, your family trip to China, and our first game of Jeopardy! Hover over (or tap) a highlighted word to see its meaning, level and pronunciation, plus the word in Greek and Swedish. Lesson 1 is still here: use the buttons at the top.",
    "spotlight": "every-other-day",
}

B.CHAPTERS = [
    ("00:00", "Chapter I • A Hard Week: Closing the Budget"),
    ("02:34", "Chapter II • Lessons That Fit Around Work"),
    ("04:57", "Chapter III • China, Hong Kong & a Cold Hanoi"),
    ("12:01", "Chapter IV • Why China? Flying & a Book for the Plane"),
    ("18:01", "Chapter V • Jimmy Carr & an Old School"),
    ("20:25", "Chapter VI • Jeopardy! Central Perk, Surströmming, Work vs Job"),
    ("35:47", "Chapter VII • Films, Christmas & Two Cultures"),
    ("41:50", "Chapter VIII • Jeopardy! For, Since & Ago"),
    ("48:52", "Chapter IX • Feedback & What's Next"),
]

B.OVERRIDES = {
    ("18:38", "Maria"): "I couldn't understand all of it. I understood the basic idea, the issue, but not exactly.",
    ("19:02", "Maria"): "Yes, the basics, but not exactly. So I was very, very…",
    ("13:21", "Maria"): "I said okay, China. I don't know… I'm afraid of long trips. I'm afraid of the aeroplane, the plane. I don't know how I can…",
}

# (raw text, actual, time, speaker, note)
B.ASR = [
    ("Wenchen Chuang", "Wenshan Zhuang", "08:51", "Lewis", "The Chinese region Lewis showed on the map: Wenshan Zhuang."),
    ("these two is 20 granders", "these two are 20 degrees", "10:14", "Maria", "You said '20 degrees'. The note-taker heard 'granders'."),
    ("And Sinai", "And China", "12:17", "Maria", "You said 'China', not 'Sinai'!"),
    ("in France", "in Friends", "24:25", "Lewis", "Lewis said 'in Friends' (the TV show), not 'in France'."),
    ("sour strömming", "surströmming", "27:37", "Maria", "The famous Swedish fermented herring."),
    ("Ever to you", "Over to you", "35:47", "Maria", "The name of the Jeopardy category."),
    ("the best french", "the best friends", "38:03", "Maria", "You said 'best friends'. The note-taker heard 'french'."),
    ("Four shins or a go", "For, since or ago", "44:10", "Maria", "The name of the Jeopardy category."),
    ("I lost all her 2 years ago", "I last saw her 2 years ago", "44:18", "Lewis", "The sentence from the Jeopardy card."),
]

# key, word, ipa, pos, level, cat, definition, greek, swedish, patterns
B.VOCAB = [
    ("closing-the-budget", "closing the budget", "/ˈkləʊ.zɪŋ ðə ˈbʌdʒ.ɪt/", "phrase", "B2", "work", "Finishing all the numbers for the year (or half-year) so the accounts are complete.", "κλείσιμο προϋπολογισμού", "bokslut / stänga budgeten", ["closing the budget"]),
    ("end-of-year", "end-of-year accounting", "/ˌend əv ˈjɪər əˈkaʊn.tɪŋ/", "noun phrase", "B2", "work", "The work accountants and economists do to close the year.", "λογιστικό κλείσιμο χρήσης", "årsbokslut", ["end of year accounting", "end of your accounting"]),
    ("in-the-weeds", "in the weeds", "/ɪn ðə ˈwiːdz/", "idiom", "C1", "work", "(informal) Extremely busy, with too much to do.", "πνιγμένος στη δουλειά", "upp över öronen", ["in the weeds"]),
    ("occupation", "occupation", "/ˌɒk.jəˈpeɪ.ʃən/", "noun", "B2", "work", "Your job title: what you are (economist, teacher).", "επάγγελμα", "yrke", ["occupation"]),
    ("subscription", "subscription", "/səbˈskrɪp.ʃən/", "noun", "B1", "everyday", "Paying regularly (e.g. every month) for a service.", "συνδρομή", "prenumeration", ["subscription"]),
    ("a-la-carte", "à la carte", "/ˌɑː lɑː ˈkɑːt/", "phrase", "C1", "everyday", "Choosing and paying for things one by one, not as a package.", "κατ' επιλογή (à la carte)", "à la carte / styckvis", ["À la carte"]),
    ("pause", "pause (your subscription)", "/pɔːz/", "verb", "B1", "everyday", "To stop something for a short time and start again later.", "παγώνω / κάνω παύση", "pausa", ["pause"]),
    ("cheapest", "the cheapest", "/ˈtʃiː.pɪst/", "adjective", "A2", "travel", "Costing the least money of all.", "το φθηνότερο", "billigast", ["cheapest"]),
    ("climate", "climate", "/ˈklaɪ.mət/", "noun", "B1", "travel", "The usual weather of a place.", "κλίμα", "klimat", ["climate"]),
    ("temperature", "temperature", "/ˈtem.prə.tʃər/", "noun", "A2", "travel", "How hot or cold something is (13 degrees).", "θερμοκρασία", "temperatur", ["temperature"]),
    ("terrified", "terrified (of flying)", "/ˈter.ə.faɪd/", "adjective", "B2", "travel", "Very, very afraid.", "τρομοκρατημένος", "livrädd", ["terrified"]),
    ("occupied", "keep yourself occupied", "/ˈɒk.jə.paɪd/", "adjective", "B2", "travel", "Busy doing something, so your mind doesn't worry.", "απασχολημένος", "sysselsatt", ["occupied"]),
    ("get-used-to", "get used to", "/ɡet ˈjuːst tə/", "phrase", "B1", "everyday", "Slowly start to feel normal about something new.", "συνηθίζω", "vänja sig vid", ["get used to"]),
    ("adapts", "adapt", "/əˈdæpt/", "verb", "B2", "everyday", "To change to fit a new situation.", "προσαρμόζομαι", "anpassa sig", ["adapts"]),
    ("download", "download", "/ˌdaʊnˈləʊd/", "verb", "A2", "learning", "To copy a file from the internet to your phone or computer.", "κατεβάζω", "ladda ner", ["download"]),
    ("alumni", "alumni", "/əˈlʌm.naɪ/", "noun", "C1", "everyday", "People who studied at the same school or university.", "απόφοιτοι", "alumner / före detta elever", ["alumni"]),
    ("frustration", "frustration", "/frʌsˈtreɪ.ʃən/", "noun", "B2", "everyday", "The feeling when you can't do or understand something.", "απογοήτευση / εκνευρισμός", "frustration", ["frustration"]),
    ("perked-up", "perk up / perked up", "/pɜːkt ˈʌp/", "phrasal verb", "C1", "phrases", "To feel more awake and full of energy (e.g. after coffee). That's why the café is called Central PERK!", "ζωντανεύω / παίρνω μπρος", "pigga upp sig", ["perked up"]),
    ("sip", "a sip", "/sɪp/", "noun", "B1", "everyday", "A very small drink.", "γουλιά", "klunk", ["sip"]),
    ("unbelievably", "unbelievably", "/ˌʌn.bɪˈliː.və.bli/", "adverb", "B2", "everyday", "So much that it's hard to believe.", "απίστευτα", "otroligt", ["unbelievably"]),
    ("smelly", "smelly", "/ˈsmel.i/", "adjective", "B1", "everyday", "With a bad smell. 'It's smelly in here, open a window!'", "βρωμερός / που μυρίζει", "illaluktande / stinkig", ["smelly"]),
    ("experiment", "experiment", "/ɪkˈsper.ɪ.mənt/", "noun", "B1", "work", "A scientific test to learn something new.", "πείραμα", "experiment", ["experiment"]),
    ("relationships", "relationships", "/rɪˈleɪ.ʃən.ʃɪps/", "noun", "B1", "family", "Connections between people, e.g. couples.", "σχέσεις", "relationer / förhållanden", ["Relationships"]),
    ("passionate", "passionate", "/ˈpæʃ.ən.ət/", "adjective", "B2", "family", "Having very strong feelings.", "παθιασμένος", "passionerad", ["passionate"]),
    ("supportive", "supportive", "/səˈpɔː.tɪv/", "adjective", "B2", "family", "Helping and encouraging someone.", "υποστηρικτικός", "stöttande", ["Supportive"]),
    ("good-ending", "a good ending", "/ə ɡʊd ˈen.dɪŋ/", "noun phrase", "B1", "phrases", "The way a film or story finishes. (Not 'a good finish'.)", "καλό τέλος", "ett lyckligt slut", ["good ending"]),
    ("every-other-day", "every other day", "/ˈev.ri ˌʌð.ər ˈdeɪ/", "phrase", "B1", "phrases", "Day yes, day no: Monday, Wednesday, Friday…", "μέρα παρά μέρα", "varannan dag", ["every other day"]),
    ("alternating", "alternating", "/ˈɔːl.tə.neɪ.tɪŋ/", "adjective", "B2", "phrases", "Changing between two things again and again.", "εναλλάξ", "omväxlande", ["alternating"]),
    ("twice", "twice", "/twaɪs/", "adverb", "A2", "phrases", "Two times. 'We close the budget twice a year.'", "δύο φορές", "två gånger", ["twice"]),
    ("itineraries", "itinerary / itineraries", "/aɪˈtɪn.ər.ər.i/", "noun", "C1", "travel", "A plan of a trip: where you go and when.", "δρομολόγιο ταξιδιού", "resplan", ["itineraries"]),
]

B.STRENGTHS = [
    {"time": "27:47", "phrase": "\"Eaten, yes. Have you ever eaten?\"", "note": "You corrected yourself into the past participle (eat → eaten) straight away."},
    {"time": "28:33", "phrase": "\"Have you ever been in Sweden?\"", "note": "You asked Lewis your own present perfect question! (Small upgrade: been TO Sweden.)"},
    {"time": "34:47", "phrase": "\"I have a lot of work until 10 July, because it's the half budget.\"", "note": "You used 'work' correctly about your own life a few minutes after learning it. Lewis: 'You smashed it!'"},
    {"time": "44:36", "phrase": "\"I haven't… I have not seen her for 2 years.\"", "note": "A hard $300 question: from 'ago' to 'haven't + for'. Perfect."},
    {"time": "45:16", "phrase": "\"I haven't seen her for 6 months, unfortunately.\"", "note": "And then you used it about your best friend in Greece. That's real English!"},
    {"time": "47:51", "phrase": "\"Every day I have to work late.\"", "note": "Correct 'have to' for something you must do every day."},
]

B.POLISHES = [
    {"time": "02:34", "topic": "Twice", "said": "each 2 times on a year", "natural": "twice a year", "why": "Two times = twice. 'We close the budget twice a year: in June and in December.'"},
    {"time": "02:34", "topic": "Work vs job", "said": "now it's the more job", "natural": "now there's more work", "why": "Work = what you do (uncountable). Job = your position: 'I like my job.'"},
    {"time": "01:35", "topic": "Evening or night?", "said": "I worked until 9 o'clock in the night.", "natural": "I worked until 9 o'clock in the evening.", "why": "Around 6–10 pm is the evening. Night is when people sleep."},
    {"time": "10:42", "topic": "Temperature", "said": "Which is the temporary?", "natural": "What's the temperature?", "why": "Temporary = not permanent. Temperature = how hot or cold it is."},
    {"time": "13:21", "topic": "Afraid of…", "said": "I am a friend so long trips.", "natural": "I'm afraid of long trips. I'm afraid of flying.", "why": "afraid OF + noun / -ing. The note-taker heard 'a friend'!"},
    {"time": "16:13", "topic": "Asking for advice", "said": "Quán recomend… if it's better to begin to buy some English book", "natural": "What would you recommend? Should I buy an easy English book?", "why": "What would you recommend? / Should I…? are polite ways to ask for advice."},
    {"time": "28:33", "topic": "Been to", "said": "Have you ever been in Sweden?", "natural": "Have you ever been to Sweden?", "why": "To talk about visiting a place: been TO."},
    {"time": "26:02", "topic": "Sleep after coffee", "said": "for me it's difficult to so to sleep with coffee", "natural": "It's hard for me to sleep after coffee.", "why": "It's hard / difficult for me to + verb. And: AFTER coffee."},
    {"time": "46:49", "topic": "The past of must", "said": "we must work late yesterday", "natural": "we had to work late yesterday", "why": "Must has no past. Use had to."},
    {"time": "47:43", "topic": "These days", "said": "every day this days", "natural": "every day these days", "why": "Plural: this day → these days."},
    {"time": "45:31", "topic": "Every other day", "said": "If not every day, the day after", "natural": "every other day", "why": "Day yes, day no = every other day."},
    {"time": "51:28", "topic": "The kind of person", "said": "I am the person that I need homework.", "natural": "I'm the kind of person who needs homework.", "why": "the kind of person WHO + verb (needs)."},
]

B.PLACES = [
    {"meta": "09:27 – 10:38", "badge": "Family Trip", "title": "1. Hong Kong & Shenzhen",
     "desc": "Your family trip after Christmas: the cheapest destination from Sweden (Japan was double the price), and about 20 degrees, much warmer than Stockholm!",
     "quote": "\"I need a little warm climate.\"", "tags": ["cheapest", "climate"]},
    {"meta": "07:13 – 09:44", "badge": "Road Trip", "title": "2. Southern China by Motorbike",
     "desc": "Lewis is also going to China on the 24th: six hours by motorbike from Hanoi, to the south-west (Wenshan). Next time: compare your itineraries!",
     "quote": "\"My plan is just to drive… and explore.\"", "tags": ["itineraries"]},
    {"meta": "18:01 – 20:25", "badge": "Comedy", "title": "3. Jimmy Carr & the Royal Grammar School",
     "desc": "You saw the comedian Jimmy Carr in Stockholm. Lewis went to the same school (Royal Grammar School) and has met him six or seven times. They're alumni!",
     "quote": "\"We're alumni of the same school.\"", "tags": ["alumni", "frustration"]},
    {"meta": "23:11 – 25:43", "badge": "Friends", "title": "4. Central Perk",
     "desc": "The café in Friends is called Central PERK, not Central Park: coffee 'perks you up' (gives you energy). A play on words!",
     "quote": "\"I've had a sip of coffee, and now I'm perked up.\"", "tags": ["perked-up", "sip"]},
    {"meta": "27:37 – 28:21", "badge": "Swedish Food", "title": "5. Surströmming",
     "desc": "Fermented Baltic herring: very Swedish, very special, and very smelly!",
     "quote": "\"It's very Swedish… it smells a lot, but not good.\"", "tags": ["smelly"]},
]

B.QUIZ = [
    {"q": "1. December is busy. I have a lot of ______ today.", "options": ["work", "job", "jobs"], "correct": 0, "explain": "Work = what you do (uncountable)."},
    {"q": "2. Yesterday we ______ work late.", "options": ["had to", "must", "musted"], "correct": 0, "explain": "The past of must = had to."},
    {"q": "3. I ______ seen my best friend for 6 months.", "options": ["haven't", "didn't", "don't"], "correct": 0, "explain": "haven't + past participle + for."},
    {"q": "4. Have you ever ______ surströmming?", "options": ["eaten", "ate", "eat"], "correct": 0, "explain": "have + past participle: eat → eaten."},
    {"q": "5. Have you ever been ______ Sweden?", "options": ["to", "in", "at"], "correct": 0, "explain": "Visiting a place: been TO."},
    {"q": "6. We talk on Monday, Wednesday and Friday: every ______ day.", "options": ["other", "after", "another"], "correct": 0, "explain": "Every other day = day yes, day no."},
    {"q": "7. A sip of coffee ______ me up!", "options": ["perks", "parks", "picks"], "correct": 0, "explain": "Perk up = get energy. Central PERK!"},
    {"q": "8. Surströmming is very ______.", "options": ["smelly", "smell", "smelling"], "correct": 0, "explain": "Smelly = with a bad smell."},
    {"q": "9. I love Christmas films with a happy ______.", "options": ["ending", "finish", "final"], "correct": 0, "explain": "A film has a good / happy ending."},
    {"q": "10. We close the budget ______ a year: in June and in December.", "options": ["twice", "two", "second"], "correct": 0, "explain": "Two times = twice."},
]

B.FLASHCARDS = ["every-other-day", "twice", "perked-up", "smelly", "good-ending", "in-the-weeds", "closing-the-budget",
                "terrified", "get-used-to", "climate", "temperature", "itineraries"]

B.EXTRA_PRACTICE_CARD = """
      <div class="sanctuary-card rounded-3xl p-6 sm:p-8 space-y-4">
        <h3 class="font-serif text-2xl font-bold text-slatewarm-900">What's Next, Homework &amp; Your Flashcards</h3>
        <div class="grid grid-cols-1 md:grid-cols-3 gap-4 text-sm text-stone-700 leading-relaxed">
          <div class="sanctuary-subcard rounded-2xl p-4"><p class="font-semibold text-sage-800 mb-1">📅 Next lesson</p>
            <p>Tell me your family's <b>itinerary</b> for China: where, when, what you're going to do. I'll tell you mine!</p></div>
          <div class="sanctuary-subcard rounded-2xl p-4"><p class="font-semibold text-sage-800 mb-1">🏠 Homework</p>
            <p>Coming soon: your <b>daily practice for your phone</b> and an easy <b>English book with audio</b> for the plane.</p></div>
          <div class="sanctuary-subcard rounded-2xl p-4"><p class="font-semibold text-sage-800 mb-1">🃏 Flashcards to download</p>
            <p>The new words from Lesson 2, ready for your flashcard app:<br><a class="font-semibold text-autumn-700 underline" href="notes/flashcards-lesson-02.csv" download>Download flashcards-lesson-02.csv</a></p></div>
        </div>
      </div>
"""

if __name__ == "__main__":
    B.build()
    with open(B.ROOT / "notes" / "flashcards-lesson-02.csv", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["Front", "Back"])
        for k, word, ipa, pos, lvl, cat, d, gr, sv, pats in B.VOCAB:
            w.writerow([f"{word} {ipa}", f"{d} | 🇬🇷 {gr} | 🇸🇪 {sv}"])
    print("flashcards-lesson-02.csv written")
