"""Build connected-story lessons into the app.

    python3 tools/lessons/build.py            # from the repo root

Starts from app.js at BASE (the last commit before this tool), applies patch_engine.py, replaces the
beats of every lesson defined in tools/lessons/ch*.py, voices new lines with ElevenLabs (voice Noémi,
needs ELEVENLABS_API_KEY; clips are cached in LF_CACHE and reused from packs/lf-*.mp3), packs them
into packs/lf-<chapter>.mp3, and updates packs/index.json, index.html and sw.js.
"""
import ast, glob, hashlib, time, importlib.util, json, os, re, subprocess, sys, urllib.request

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = "71a231f"  # main before the lesson redesign
CACHE = os.environ.get("LF_CACHE", os.path.join(HERE, ".cache"))
VOICE = "3w3wekuD5gl2p2VY6XPZ"  # Noémi, the app's voice
sys.path.insert(0, HERE)
import patch_engine  # noqa: E402

CLIP_FIELDS = ("lines", "reply")
ONE_FIELDS = ("prompt", "clip")
MAP_FIELDS = ("say", "copies", "wrongSay")


def git_show(rev, path):
    return subprocess.run(["git", "show", f"{rev}:{path}"], cwd=ROOT, capture_output=True, check=True).stdout.decode("utf8")


def load_chapters(only=()):
    out = []
    for f in sorted(glob.glob(os.path.join(HERE, "ch*.py")), key=lambda f: int(re.sub(r"\D", "", os.path.basename(f)))):
        if only and os.path.basename(f)[:-3] not in only:
            continue
        spec = importlib.util.spec_from_file_location(os.path.basename(f)[:-3], f)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        out.append((os.path.basename(f)[:-3], m.LESSONS))
    return out


# New letters per chapter (m, a, p, e come first). A spelling game only lets her tap letters she has met.
LETTER_PLAN = {"ch1": ["m", "a", "p", "e"], "ch2": ["l", "k"], "ch3": ["i", "c"], "ch4": ["t", "o"], "ch5": ["b", "á", "z"],
               "ch6": ["h", "é", "j", "sz"], "ch7": ["s", "v"], "ch8": ["n", "gy", "r"], "ch9": ["f", "u", "d"], "ch10": ["zs", "ó"],
               "ch11": ["cs", "ú"], "ch12": ["g", "ü"], "ch13": ["ő", "í", "ny"], "ch14": ["ly"], "ch15": ["ö"], "ch16": [],
               "ch17": ["ty"], "ch18": ["ű"]}
TEXT_KEYS = {"lines", "reply", "prompt", "clip", "say", "copies", "wrongSay", "line"}


def strings(v):
    if isinstance(v, str):
        yield v
    elif isinstance(v, list):
        for x in v:
            yield from strings(x)
    elif isinstance(v, dict):
        for k, x in v.items():
            if k not in TEXT_KEYS and k != "e":
                yield from strings(x)


def seen_values(lessons):
    """Every id-like value the original lessons use, per beat type and field."""
    seen, keys = {}, {}
    for les in lessons:
        for b in les.get("beats", []):
            keys.setdefault(b["t"], set()).update(b)
            for k, v in b.items():
                if k in TEXT_KEYS or k == "t":
                    continue
                seen.setdefault(k, set()).update(strings(v))
    return seen, keys


def main():
    check = "--check" in sys.argv
    only = [a for a in sys.argv[1:] if a.startswith("ch")]
    src = git_show(BASE, "app.js")
    words = {i: ast.literal_eval(h) for i, h in re.findall(r'\{id:"([a-z0-9_]+)",hu:("(?:[^"\\]|\\.)*")', src)}
    worlds = {i: re.findall(r'"([^"]+)"', w) for i, w in re.findall(r'\{id:"([a-z0-9_]+)",hu:"(?:[^"\\]|\\.)*"[^{}]*?worlds:\[([^\]]*)\]', src)}
    src = patch_engine.patch(src)
    index = json.loads(git_show(BASE, "packs/index.json"))
    cur_index = json.load(open(os.path.join(ROOT, "packs", "index.json")))

    # ---- lesson data module (JSON) ----
    lines = src.split("\n")
    di = next(i for i, l in enumerate(lines) if l.startswith("__d(function(a,t,e,m,_,s,l){_.exports=") and '"lessons"' in l[:400000])
    head = "__d(function(a,t,e,m,_,s,l){_.exports="
    data, end = json.JSONDecoder().raw_decode(lines[di][len(head):])
    tail = lines[di][len(head) + end:]
    # ---- caption text module ----
    ti = next(i for i, l in enumerate(lines) if l.startswith("__d(function(a,_,e,l,o,t,s){o.exports={st_nyisd_kaput"))
    txt_line = lines[ti]
    known_txt = set(re.findall(r'[{,]([a-z][a-z0-9_]*):"', txt_line[:len(txt_line)]))
    known = set(index["audio"]) | known_txt
    # a new line whose text is already recorded under some key reuses that recording
    by_text = {}
    for k, v in re.findall(r'[{,]([a-z][a-z0-9_]*):("(?:[^"\\]|\\.)*")', txt_line):
        if k in index["audio"]:
            by_text.setdefault(ast.literal_eval(v), k)

    new_text = {}  # key -> text

    def key_of(x):
        if not isinstance(x, str) or not x:
            return x
        if x in known:
            return x
        if x in by_text:
            return by_text[x]
        k = "lf_" + hashlib.sha1(x.encode("utf8")).hexdigest()[:10]
        new_text[k] = x
        return k

    all_txt = {k: ast.literal_eval(v) for k, v in re.findall(r'[{,]([a-z][a-z0-9_]*):("(?:[^"\\]|\\.)*")', txt_line)}

    KEEP_ORIGINAL = {l.strip() for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "original_word_clips.txt"), encoding="utf8") if l.strip() and not l.startswith("#")}

    def story_voice(k):
        """The same words as clip k, recorded in the story voice: the app's first word recordings are another, flatter voice,
        and a lesson must sound like one person from start to finish."""
        if k in KEEP_ORIGINAL:
            return k
        nk = "lf_" + hashlib.sha1(("story voice:" + all_txt[k]).encode("utf8")).hexdigest()[:10]
        new_text[nk] = all_txt[k]
        return nk

    def conv(v):
        return {**v, "k": key_of(v["k"])} if isinstance(v, dict) and "k" in v else key_of(v)

    by_id = {l["id"]: l for l in data["lessons"]}
    seen, beat_keys = seen_values(data["lessons"])
    seen.setdefault("step", set()).update(["trace", "spell", "letter", "clap", "read", "readsent"])
    beat_keys["ask"] = set(beat_keys["repeat"])
    chapter_of = {lid: c["id"] for c in data["chapters"] for lid in c["lessons"]}
    problems = []

    def label(w):
        hu = (data["entities"].get(w) or {}).get("hu") or words.get(w)
        if not hu:
            problems.append(f"step word {w!r} is not a picture word id")
            hu = w
        return hu

    chapter_keys = {}
    word_report = []
    chapters = load_chapters(only)
    for chname, lessons in chapters:
        keys = set()
        want = [l for l in next(c for c in data["chapters"] if c["id"] == chname)["lessons"]]
        got = [l["id"] for l in lessons]
        if got != want:
            problems.append(f"{chname}: lessons must be {want}, got {got}")
        for les in lessons:
            if les["id"] not in by_id:
                raise SystemExit(f"unknown lesson id {les['id']}")
            for n, b in enumerate(les["beats"]):
                where = f"{les['id']} beat {n} ({b.get('t')})"
                if b.get("t") not in beat_keys:
                    problems.append(f"{where}: unknown beat type")
                    continue
                for k in set(b) - beat_keys[b["t"]] - {"place", "night", "cast", "props", "lines", "prompt"}:
                    problems.append(f"{where}: field {k!r} is never used on this beat type")
                for k, v in b.items():
                    if k in TEXT_KEYS or k == "t":
                        continue
                    if k == "step":
                        if v.get("t") not in seen["step"]:
                            problems.append(f"{where}: unknown step type {v.get('t')!r}")
                        continue
                    for x in strings(v):
                        if x not in seen.get(k, ()):
                            problems.append(f"{where}: {k} value {x!r} never appears in the original lessons")
            kinds = [b["step"]["t"] if b["t"] == "step" else b["t"] for b in les["beats"]]
            if sum(k in ("trace", "spell", "letter") for k in kinds) < 2:
                problems.append(f"{les['id']}: fewer than two writing steps")
            if not 2 <= kinds.count("ask") <= 4 or not 2 <= kinds.count("repeat") <= 5:
                problems.append(f"{les['id']}: needs 2-4 ask and 2-5 repeat (has {kinds.count('ask')} / {kinds.count('repeat')})")
            meets = [b for b in les["beats"] if b["t"] == "meet"]
            if len(meets) > 1 or any(len(b.get("who", [])) > 3 or not b.get("lines") for b in meets):
                problems.append(f"{les['id']}: at most one 'touch each card' (meet) beat, with a lead-in line and at most 3 cards "
                                f"(has {len(meets)}, sizes {[len(b.get('who', [])) for b in meets]})")
            if kinds[-1] != "reward":
                problems.append(f"{les['id']}: must end with the reward beat")
            def deep(v, text=False):  # convert every line, at any depth (seek spots, cook steps, doors...)
                if isinstance(v, dict):
                    if "k" in v and text:
                        return conv(v)
                    return {k: deep(x, text or k in TEXT_KEYS) for k, x in v.items()}
                if isinstance(v, list):
                    return [deep(x, text) for x in v]
                return key_of(v) if text and isinstance(v, str) else v

            beats = [deep(json.loads(json.dumps(b))) for b in les["beats"]]
            beats, said = say_words(beats, worlds, index["audio"], story_voice)
            by_id[les["id"]]["words"] = said  # the Szavak-tab words she is asked to say here
            by_id[les["id"]]["worlds"] = sorted({x for w in said for x in worlds[w]})
            word_report.append((les["id"], said))
            if os.environ.get("LF_SHOW") == les["id"]:
                print(" > ".join(b["clip"] if str(b.get("clip", "")).startswith("w_") else (b.get("step") or b)["t"] for b in beats))
            keys |= set(re.findall(r'"(lf_[0-9a-f]{10})"', json.dumps(beats)))
            by_id[les["id"]]["beats"] = beats
            # lettersUpTo() reads the letters a child knows from lesson.steps, so list the letters taught here
            by_id[les["id"]]["steps"] = [{"t": "letter", "l": b["step"]["l"]} for b in beats if b.get("t") == "step" and b["step"]["t"] == "letter"]
            for b in beats:  # words for the spelling, clapping and reading games
                st = b.get("step") or {}
                for w in st.get("words", []) + ([st["word"]] if st.get("word") else []):
                    if w not in data["read"]:
                        hu = label(w)
                        data["read"][w] = [hu[:1].upper() + hu[1:], syllables(hu)]
                    hu = data["read"][w][0]
                    if st["t"] in ("spell", "clap", "read", "letter"):
                        if f"lszo_{w}" not in index["audio"] and f"w_{w}" in index["audio"]:
                            index["audio"][f"lszo_{w}"] = index["audio"][f"w_{w}"]  # the app's own recording of the word
                            new_text.setdefault(f"lszo_{w}", f"{hu}!")
                        for k, t in ((f"lrakd_{w}", f"Rakd ki: {hu.lower()}!"), (f"lszo_{w}", f"{hu}!")):
                            if k not in known and k not in index["audio"]:
                                new_text[k] = t
                                keys.add(k)
        chapter_keys[chname] = sorted(keys)
    # the three prompts every speaking step plays, in the story voice too
    again = [l.strip() for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "revoice.txt"), encoding="utf8") if l.strip() and not l.startswith("#")]
    PROMPTS = {k: story_voice(k) for k in ["mondd", "tejossz", "hallgasd"] + again}
    first = next(iter(chapter_keys))
    chapter_keys[first] = sorted(set(chapter_keys[first]) | set(PROMPTS.values()))

    # letter sounds for every letter (the step games say lbn_<letter> and lbetu_<letter>)
    for g, lid in LETTER_IDS.items():
        for pre, src_pre in (("lbn_", "ln_"), ("lbetu_", "lt_")):
            if pre + g not in index["audio"] and src_pre + lid in index["audio"]:
                index["audio"][pre + g] = index["audio"][src_pre + lid]
                m = re.search(r'[{,]' + src_pre + lid + r':("(?:[^"\\]|\\.)*")', txt_line)
                if m and pre + g not in known_txt:
                    new_text[pre + g] = ast.literal_eval(m.group(1))

    # every spelled word must have a letter the child already knows, or the game has nothing to tap
    known_letters, done = set(), {c for c, _ in chapters}
    for ch in data["chapters"]:
        taught = []
        for lid in ch["lessons"]:
            les = by_id[lid]
            taught += [st["l"] for st in les["steps"] if st["t"] == "letter"]
            known_letters |= set(taught)
            for b in les.get("beats", []):
                st = b.get("step") or {}
                if st.get("t") == "spell":
                    for w in st["words"]:
                        if not set(graphemes(data["read"][w][0])) & known_letters:
                            problems.append(f"{lid}: spell {w!r} has no letter she knows yet ({sorted(known_letters)})")
        if ch["id"] in done and sorted(set(taught)) != sorted(LETTER_PLAN[ch["id"]]):
            problems.append(f"{ch['id']}: letter steps must teach exactly {LETTER_PLAN[ch['id']]}, found {sorted(set(taught))}")
        known_letters |= set(LETTER_PLAN[ch["id"]])  # chapters not rewritten yet still count as taught
    if problems:
        raise SystemExit("\n".join(["PROBLEMS:"] + problems))
    if check:
        few = [f"{i} ({len(w)})" for i, w in word_report if len(w) < 3]
        print(f"say-the-word steps: {sum(len(w) for _, w in word_report)} in {len(word_report)} lessons" + (f"; fewer than 3 in: {', '.join(few)}" if few else ""))
        print(f"check ok: {len(new_text)} new lines")
        return

    lines[di] = head + json.dumps(data, ensure_ascii=True, separators=(",", ":")) + tail
    add = ",".join(f"{json.dumps(k)}:{json.dumps(v, ensure_ascii=True)}" for k, v in sorted(new_text.items()))
    if add:
        lines[ti] = txt_line.replace("o.exports={", "o.exports={" + add + ",", 1)
    src = "\n".join(lines)

    # ---- audio ----
    os.makedirs(CACHE, exist_ok=True)
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(3) as pool:  # voice the missing clips side by side
        def one(k):
            try:
                clip_for(k, new_text[k], cur_index)
            except Exception as e:
                return f"{k}: {new_text[k]!r}: {e}"
        failed = [f for f in pool.map(one, sorted({k for ks in chapter_keys.values() for k in ks})) if f]
    if failed:
        raise SystemExit("\n".join(["NOT VOICED (run again):"] + failed))
    for chname, keys in chapter_keys.items():
        blob = b""
        for k in keys:
            clip = clip_for(k, new_text[k], cur_index)
            index["audio"][k] = [f"lf_{chname}", len(blob), len(clip)]
            blob += clip
        # The pack's name carries its content hash: a device must never join one build's index to another
        # build's pack (it would play the wrong words), and a page still running the previous build keeps
        # finding the files its own index names.
        fname = f"lf-{chname}-{hashlib.sha1(blob).hexdigest()[:10]}.mp3"
        open(os.path.join(ROOT, "packs", fname), "wb").write(blob)
        index["files"][f"lf_{chname}"] = fname
    for k, nk in PROMPTS.items():
        index["audio"][k] = index["audio"][nk]
    live = set(index["files"].values()) | set(json.loads(git_show("origin/main", "packs/index.json"))["files"].values())
    for f in os.listdir(os.path.join(ROOT, "packs")):  # drop packs that neither this build nor the published one uses
        if re.fullmatch(r"lf-ch\d+-[0-9a-f]{10}\.mp3", f) and f not in live:
            os.remove(os.path.join(ROOT, "packs", f))
    index_json = json.dumps(index, ensure_ascii=False, separators=(",", ":"))
    open(os.path.join(ROOT, "packs", "index.json"), "w", encoding="utf8").write(index_json)
    # ...and the app asks for exactly its own index; with an old index the new lines are missing and the
    # device's robot voice reads them instead.
    ih = hashlib.sha1(index_json.encode("utf8")).hexdigest()[:10]
    assert src.count('fetch("packs/index.json")') == 1
    src = src.replace('fetch("packs/index.json")', f'fetch("packs/index.json?v={ih}")')
    # A download that failed once (no signal for a moment) must be tried again, not remembered as "no recording"
    # until the app is closed: that leaves the device's robot voice reading the whole chapter.
    for a, b in ((".catch(()=>null).then(n=>t=n),c}", ".catch(()=>null).then(n=>(n||(c=null),t=n)),c}"),
                 (".then(n=>n.ok?n.arrayBuffer():null).catch(()=>null),u[n]):", ".then(n=>n.ok?n.arrayBuffer():null).catch(()=>null).then(b=>(b||delete u[n],b)),u[n]):")):
        assert src.count(a) == 1, a
        src = src.replace(a, b)

    open(os.path.join(ROOT, "app.js"), "w", encoding="utf8").write(src)
    h = hashlib.sha1(src.encode("utf8")).hexdigest()[:10]
    for f in ("index.html", "sw.js"):
        p = os.path.join(ROOT, f)
        s = open(p, encoding="utf8").read()
        s = re.sub(r"app\.js\?v=[0-9a-f]+", f"app.js?v={h}", s)
        if f == "sw.js":
            s = re.sub(r'const CACHE = "mk-[0-9a-f]+";', f'const CACHE = "mk-{h}";', s)
            s = re.sub(r'"packs/index\.json(\?v=[0-9a-f]+)?"', f'"packs/index.json?v={ih}"', s)
            s = re.sub(r"// Magyar Kaland offline cache \([0-9a-f]+\)", f"// Magyar Kaland offline cache ({h})", s)
        open(p, "w", encoding="utf8").write(s)
    print(f"app.js {h}; {len(new_text)} new lines; " + ", ".join(f"{c}: {len(k)} clips" for c, k in chapter_keys.items()))


LETTER_IDS = {**{c: c for c in "abcdefghijklmnopqrstuvwxyz"}, "cs": "cs", "dz": "dz", "dzs": "dzs", "gy": "gy", "ly": "ly", "ny": "ny", "sz": "sz", "ty": "ty", "zs": "zs",
              "á": "aa", "é": "ee", "í": "ii", "ó": "oo", "ö": "oe", "ő": "ooe", "ú": "uu", "ü": "ue", "ű": "uue"}
DIGRAPHS = ("dzs", "cs", "dz", "gy", "ly", "ny", "sz", "ty", "zs")
VOWELS = set("aáeéiíoóöőuúüű")


MAX_SAID = 5


def say_words(beats, worlds, audio, voice):
    """Link the lesson to the Szavak sections: after a word from a section is found, given, counted, stroked, written
    or first shown, a short step asks her to say it ("Mondd velem! Alma."), using the Szavak tab's own recording."""
    def ok(w):
        return isinstance(w, str) and worlds.get(w) and "w_" + w in audio

    def used(b):  # words the child acts on in this beat
        t, st = b["t"], b.get("step") or {}
        if t in ("find", "drag"):
            return [b.get("answer")]
        if t == "count":
            return [b.get("item")]
        if t == "seek":
            return list(b.get("order", []))
        if t == "pet":
            return [b.get("who")]
        return st.get("words", []) + [st.get("word")]

    def shown(b):  # words only pictured in this beat
        out = [c.get("id") for c in b.get("cast", []) if isinstance(c, dict)] + [p.get("id") for p in b.get("props", []) if isinstance(p, dict)]
        out += [x for k in ("among", "items") for x in b.get(k, []) if isinstance(x, str)]
        return [w for w in out if w not in ("emma", "cica", "kutya", "maci", "papa", "mama")]  # the family is not vocabulary to drill

    already = {b["clip"][2:] for b in beats if b["t"] in ("repeat", "ask") and str(b.get("clip", "")).startswith("w_")}
    cands = []  # (rank, beat index, word); lower rank is chosen first
    for rank, get in ((0, used), (2, shown)):
        for i, b in enumerate(beats[:-1]):
            for w in get(b):
                if ok(w) and w not in already:
                    cands.append((rank + (beats[i + 1]["t"] == "repeat"), i, w))
    target = max(3, min(MAX_SAID, len({w for r, i, w in cands if r < 2})))
    after = {}  # beat index -> word; one word per moment, each word once
    for r, i, w in sorted(cands):
        if len(after) < target and i not in after and w not in after.values():
            after[i] = w
    out, scene, restore = [], {"cast": [], "props": []}, False
    for i, b in enumerate(beats):
        if restore:  # the word step replaced the picture; put the story scene back
            b = {**scene, **b}
        restore = False
        scene = {k: b.get(k, scene[k]) for k in scene}
        out.append(b)
        if i in after:
            w = after[i]  # the word's own picture, alone and large, so it is clear what she is naming
            clip = voice("w_" + w)
            out.append({"t": "repeat", "lines": ["mondd", clip], "clip": clip, "props": [], "cast": [{"id": w, "x": 0.5, "sz": 0.6}]})
            restore = True
    return out, sorted(already & {w for w in worlds if worlds[w]}) + [after[i] for i in sorted(after)]


def graphemes(w):
    out, i = [], 0
    w = w.lower()
    while i < len(w):
        d = next((d for d in DIGRAPHS if w.startswith(d, i)), None)
        out.append(d or w[i])
        i += len(d) if d else 1
    return [g for g in out if g.strip()]


def syllables(w):
    """Hungarian syllables: each vowel is a nucleus; one consonant before a vowel starts the next syllable."""
    g = graphemes(w)
    out, cur = [], ""
    for i, x in enumerate(g):
        if x in VOWELS and any(c in VOWELS for c in cur):
            # move the last consonants (one) to the new syllable
            j = len(cur)
            tail = ""
            gs = graphemes(cur)
            if gs and gs[-1] not in VOWELS:
                tail = gs[-1]
                cur = "".join(gs[:-1])
            out.append(cur)
            cur = tail
        cur += x
    out.append(cur)
    return [s for s in out if s]


def clip_for(key, text, cur_index):
    path = os.path.join(CACHE, key + ".mp3")
    if os.path.exists(path):
        return open(path, "rb").read()
    ent = cur_index["audio"].get(key)
    if key in os.environ.get("LF_REDO", "").split(","):
        ent = None  # record this one again
    if ent and ent[0] in cur_index["files"] and os.path.exists(os.path.join(ROOT, "packs", cur_index["files"][ent[0]])):
        b = open(os.path.join(ROOT, "packs", cur_index["files"][ent[0]]), "rb").read()[ent[1]:ent[1] + ent[2]]
        if b:
            open(path, "wb").write(b)
            return b
    tmp = path + ".raw.mp3"
    best = None
    for take in range(int(os.environ.get("LF_TAKES", 3))):  # keep the take that speech recognition hears as the text
        open(tmp, "wb").write(tts(text))
        heard = stt(tmp)
        score = similar(heard, text)
        if not best or score > best[0]:
            best = (score, open(tmp, "rb").read(), heard)
        if score >= 0.9:
            break
    open(tmp, "wb").write(best[1])
    if best[0] < 0.9:
        print(f"  CHECK {key}: {text!r} heard as {best[2]!r}", flush=True)
    subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", tmp, "-af", "silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse",
                    "-ar", "44100", "-ac", "1", "-b:a", "64k", path], check=True)
    os.remove(tmp)
    print("  voiced", key, text, flush=True)
    return open(path, "rb").read()


def norm(t):
    return "".join(c for c in t.lower() if c.isalpha())


def similar(a, b):
    import difflib
    return difflib.SequenceMatcher(None, norm(a), norm(b)).ratio()


def stt(path):
    for attempt in range(6):
        t = stt_once(path)
        if t is not None:
            return t
        time.sleep(4 * (attempt + 1))
    return ""


def stt_once(path):
    r = subprocess.run(["curl", "-s", "https://api.elevenlabs.io/v1/speech-to-text", "-H", "xi-api-key: " + os.environ["ELEVENLABS_API_KEY"],
                        "-F", "model_id=scribe_v1", "-F", "language_code=hun", "-F", "file=@" + path], capture_output=True, text=True)
    try:
        return json.loads(r.stdout).get("text")
    except ValueError:
        return None


def tts(text):
    body = {"text": text, "model_id": "eleven_v3", "language_code": "hu",
            "voice_settings": {"stability": 0.5, "similarity_boost": 0.8, "style": 0.0, "use_speaker_boost": True}}
    req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}?output_format=mp3_44100_128",
                                 json.dumps(body).encode(), {"xi-api-key": os.environ["ELEVENLABS_API_KEY"], "Content-Type": "application/json"})
    for attempt in range(8):
        try:
            return urllib.request.urlopen(req, timeout=120).read()
        except Exception as e:  # busy or a network hiccup: wait and retry
            if attempt == 7:
                raise
            time.sleep(4 * (attempt + 1))


if __name__ == "__main__":
    main()
