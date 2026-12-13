# Connected-story lessons

Every Kaland lesson is one story. These files hold the rewritten lessons and the build that puts
them into the app.

## Rules for a lesson

1. **One story, start to finish.** Each beat follows from the one before. A problem appears
   early, and the lesson solves it step by step. Nothing like "tap the four cards" with no reason.
2. **Every question gets answered next.** A question is followed by a beat where she answers
   it, by choosing (`find`, `drag`) or by saying it (`ask`). The story then uses that answer.
3. **Talking:** 3–4 `repeat` (say it after me) and 2–3 `ask` (a character asks, she answers out
   loud, then she hears the right answer). The time she gets to speak grows with the length
   of the sentence, from 3 s up to 9 s.
4. **Writing in every lesson,** at least twice. Writing uses `step` with `spell` (put letters in
   order), `trace` (write the word with a finger) or `letter` (one letter). The story gives the
   reason: a name on the cat's bowl, a place card, a letter, a shopping list, a sign.
5. **One game that fits the story,** and a different kind in each lesson of a chapter. A
   `puzzle` only appears when something really needs putting back together, like a torn letter.
   Game types:
   - `seek`, `drag`, `count`, `home` (basket), `copy`, `pet`, `cook`
   - `sort`, but only with bins from the lesson's topic
   - `puzzle`
   - `step` games: `clap`, `read`, `readsent`
6. Keep the lesson `id`, `title` and `reward`, so her progress and wardrobe stay as they are.

## Beats

The beat format is the one module 6002 plays (`tap`, `meet`, `say`, `find`, `drag`, `seek`, `pet`,
`count`, `copy`, `home`, `grow`, `cook`, `sort`, `puzzle`, `step`, `repeat`, `reward`), plus the new
`ask`:

```python
{"t": "ask", "lines": ["Mit iszik a cica?"], "clip": "A cica tejet iszik."}
```

A line is either an existing audio key (`"st_kastely"`) or new Hungarian text. The build voices
new text with ElevenLabs (voice Noémi, model v3, Hungarian), checks each clip with speech
recognition (and re-records it if it is misheard), and packs the clips into
`packs/lf-<chapter>.mp3`. `{"k": text, "who": "papa"}` makes a character say the line.

## Writing steps

```python
{"t": "step", "lines": ["Írd le: mama!"], "step": {"t": "trace", "word": "mama"}}
{"t": "step", "lines": ["Rakd ki: alma!"], "step": {"t": "spell", "words": ["alma"], "n": 1}}
{"t": "step", "lines": ["Mivel kezdődik a keksz?"], "step": {"t": "letter", "l": "k", "word": "keksz"}}
```

A step word is a picture word id (`alma`, `zsiraf`, `kenyer`), as used by `find` and `drag` in
the original lessons; the app shows its picture and its Hungarian spelling. In `spell` she taps
only letters she has met, the rest are filled in, so each word needs at least one known letter.
`LETTER_PLAN` in `build.py` lists the new letters of each chapter; a chapter teaches exactly those
with `letter` steps.

## Check

```sh
python3 tools/lessons/dump.py ch2            # the original lessons of a chapter, with texts
python3 tools/lessons/build.py --check ch2   # validate ch2.py without voicing or writing files
```

## Build

```sh
python3 tools/lessons/build.py   # needs ELEVENLABS_API_KEY for new lines; LF_CACHE = clip cache
```

The build starts from `app.js` at the commit named in `BASE`. It applies `patch_engine.py` and
replaces the beats of every lesson in `ch*.py`. Then it writes `app.js`, `packs/index.json` and
the new packs, and bumps the version in `index.html` and `sw.js`.
