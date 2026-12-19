# Maria — English with Lewis

Live site: https://log210788.github.io/Anonymous-A/

- `index.html` = newest lesson (Lesson 2, `_build/build_l2.py`); `lesson-01.html` = Lesson 1 (`_build/build.py`). Both use the shared Preply Sanctuary template. Run `python -I _build/build.py` and `python -I _build/build_l2.py`. Add a lesson: copy build_l2.py, point it at the new transcript, set OUTFILE, and update LESSONS in build.py
- `notes/`: lesson notes (Markdown) and `flashcards.csv`
- `transcripts/`, `teacher/`: local only (not published). The site shows a redacted transcript.

## Daily practice app (`practice/`)
Phone practice for Maria, based on Dominika's verb app: build the sentence (word tiles), Words (English ↔ Greek) and Grammar, with Anki-style daily review.
- Private link (keeps progress on all devices): `https://log210788.github.io/Anonymous-A/practice/?k=<key>`; the key is allowed in `D:\class aids\code\database.rules.json` under `sync`.
- Answers are logged to Firebase `/practice/maria/events`; see them with `D:\tutor\practice-dashboard\refresh-maria.ps1`.
- After a new lesson: add sentences to `BUILD` / `CHOICE` in `practice/index.html`, update `LESSON`, then run `python _build/build_practice.py` to refresh the word list.
