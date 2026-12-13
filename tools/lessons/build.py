"""Build connected-story lessons into the app.

    python3 tools/lessons/build.py            # from the repo root

Starts from app.js at BASE (the last commit before this tool), applies patch_engine.py, replaces the
beats of every lesson defined in tools/lessons/ch*.py, voices new lines with ElevenLabs (voice Noémi,
needs ELEVENLABS_API_KEY; clips are cached in LF_CACHE and reused from packs/lf-*.mp3), packs them
into packs/lf-<chapter>.mp3, and updates packs/index.json, index.html and sw.js.
"""
import ast, glob, hashlib, importlib.util, json, os, re, subprocess, sys, urllib.request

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


def load_chapters():
    out = []
    for f in sorted(glob.glob(os.path.join(HERE, "ch*.py"))):
        spec = importlib.util.spec_from_file_location(os.path.basename(f)[:-3], f)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        out.append((os.path.basename(f)[:-3], m.LESSONS))
    return out


def main():
    src = git_show(BASE, "app.js")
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

    new_text = {}  # key -> text

    def key_of(x):
        if not isinstance(x, str) or not x:
            return x
        if x in known:
            return x
        k = "lf_" + hashlib.sha1(x.encode("utf8")).hexdigest()[:10]
        new_text[k] = x
        return k

    def conv(v):
        return {**v, "k": key_of(v["k"])} if isinstance(v, dict) and "k" in v else key_of(v)

    by_id = {l["id"]: l for l in data["lessons"]}
    chapter_keys = {}
    for chname, lessons in load_chapters():
        keys = set()
        for les in lessons:
            if les["id"] not in by_id:
                raise SystemExit(f"unknown lesson id {les['id']}")
            beats = []
            for b in les["beats"]:
                b = json.loads(json.dumps(b))
                for f in CLIP_FIELDS:
                    if f in b:
                        b[f] = [conv(x) for x in b[f]]
                for f in ONE_FIELDS:
                    if f in b:
                        b[f] = conv(b[f])
                for f in MAP_FIELDS:
                    if isinstance(b.get(f), dict):
                        b[f] = {kk: conv(vv) for kk, vv in b[f].items()}
                if b.get("t") == "cook":
                    for st in b["steps"]:
                        st["line"] = conv(st["line"])
                beats.append(b)
                for f in CLIP_FIELDS + ONE_FIELDS:
                    vals = b.get(f) if isinstance(b.get(f), list) else [b.get(f)]
                    for v in vals:
                        k = v["k"] if isinstance(v, dict) else v
                        if isinstance(k, str) and k.startswith("lf_"):
                            keys.add(k)
                for f in MAP_FIELDS:
                    for v in (b.get(f) or {}).values():
                        k = v["k"] if isinstance(v, dict) else v
                        if isinstance(k, str) and k.startswith("lf_"):
                            keys.add(k)
            by_id[les["id"]]["beats"] = beats
            # lettersUpTo() reads the letters a child knows from lesson.steps, so list the letters taught here
            by_id[les["id"]]["steps"] = [{"t": "letter", "l": b["step"]["l"]} for b in beats if b.get("t") == "step" and b["step"]["t"] == "letter"]
            for b in beats:  # words for the spelling, clapping and reading games
                st = b.get("step") or {}
                for w in st.get("words", []) + ([st["word"]] if st.get("word") else []):
                    if w not in data["read"]:
                        data["read"][w] = [w[:1].upper() + w[1:], syllables(w)]
                    if st["t"] in ("spell", "clap", "read"):
                        for k, t in ((f"lrakd_{w}", f"Rakd ki: {w}!"), (f"lszo_{w}", f"{w[:1].upper() + w[1:]}!")):
                            if k not in known:
                                new_text[k] = t
                                keys.add(k)
        chapter_keys[chname] = sorted(keys)

    # letter sounds for every letter (the step games say lbn_<letter> and lbetu_<letter>)
    for g, lid in LETTER_IDS.items():
        for pre, src_pre in (("lbn_", "ln_"), ("lbetu_", "lt_")):
            if pre + g not in index["audio"] and src_pre + lid in index["audio"]:
                index["audio"][pre + g] = index["audio"][src_pre + lid]
                m = re.search(r'[{,]' + src_pre + lid + r':("(?:[^"\\]|\\.)*")', txt_line)
                if m and pre + g not in known_txt:
                    new_text[pre + g] = ast.literal_eval(m.group(1))

    # every spelled word must have a letter the child already knows, or the game has nothing to tap
    known_letters = set()
    for les in data["lessons"]:
        known_letters |= {st["l"] for st in les["steps"] if st["t"] == "letter"}
        for b in les.get("beats", []):
            st = b.get("step") or {}
            if st.get("t") == "spell":
                for w in st["words"]:
                    if not set(graphemes(w)) & known_letters:
                        raise SystemExit(f"{les['id']}: spell {w!r} has no known letter yet ({sorted(known_letters)})")

    lines[di] = head + json.dumps(data, ensure_ascii=True, separators=(",", ":")) + tail
    add = ",".join(f"{json.dumps(k)}:{json.dumps(v, ensure_ascii=True)}" for k, v in sorted(new_text.items()))
    if add:
        lines[ti] = txt_line.replace("o.exports={", "o.exports={" + add + ",", 1)
    src = "\n".join(lines)

    # ---- audio ----
    os.makedirs(CACHE, exist_ok=True)
    for chname, keys in chapter_keys.items():
        blob = b""
        for k in keys:
            clip = clip_for(k, new_text[k], cur_index)
            index["audio"][k] = [f"lf_{chname}", len(blob), len(clip)]
            blob += clip
        fname = f"lf-{chname}.mp3"
        open(os.path.join(ROOT, "packs", fname), "wb").write(blob)
        index["files"][f"lf_{chname}"] = fname
    json.dump(index, open(os.path.join(ROOT, "packs", "index.json"), "w"), ensure_ascii=False, separators=(",", ":"))

    open(os.path.join(ROOT, "app.js"), "w", encoding="utf8").write(src)
    h = hashlib.sha1(src.encode("utf8")).hexdigest()[:10]
    for f in ("index.html", "sw.js"):
        p = os.path.join(ROOT, f)
        s = open(p, encoding="utf8").read()
        s = re.sub(r"app\.js\?v=[0-9a-f]+", f"app.js?v={h}", s)
        if f == "sw.js":
            s = re.sub(r'const CACHE = "mk-[0-9a-f]+";', f'const CACHE = "mk-{h}";', s)
            s = re.sub(r"// Magyar Kaland offline cache \([0-9a-f]+\)", f"// Magyar Kaland offline cache ({h})", s)
        open(p, "w", encoding="utf8").write(s)
    print(f"app.js {h}; {len(new_text)} new lines; " + ", ".join(f"{c}: {len(k)} clips" for c, k in chapter_keys.items()))


LETTER_IDS = {**{c: c for c in "abcdefghijklmnopqrstuvwxyz"}, "cs": "cs", "dz": "dz", "dzs": "dzs", "gy": "gy", "ly": "ly", "ny": "ny", "sz": "sz", "ty": "ty", "zs": "zs",
              "á": "aa", "é": "ee", "í": "ii", "ó": "oo", "ö": "oe", "ő": "ooe", "ú": "uu", "ü": "ue", "ű": "uue"}
DIGRAPHS = ("dzs", "cs", "dz", "gy", "ly", "ny", "sz", "ty", "zs")
VOWELS = set("aáeéiíoóöőuúüű")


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
    if ent and ent[0] in cur_index["files"] and os.path.exists(os.path.join(ROOT, "packs", cur_index["files"][ent[0]])):
        b = open(os.path.join(ROOT, "packs", cur_index["files"][ent[0]]), "rb").read()[ent[1]:ent[1] + ent[2]]
        if b:
            open(path, "wb").write(b)
            return b
    tmp = path + ".raw.mp3"
    best = None
    for take in range(3):  # keep the take that speech recognition hears as the text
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
    r = subprocess.run(["curl", "-s", "https://api.elevenlabs.io/v1/speech-to-text", "-H", "xi-api-key: " + os.environ["ELEVENLABS_API_KEY"],
                        "-F", "model_id=scribe_v1", "-F", "language_code=hun", "-F", "file=@" + path], capture_output=True, text=True)
    try:
        return json.loads(r.stdout).get("text", "")
    except ValueError:
        return ""


def tts(text):
    body = {"text": text, "model_id": "eleven_v3", "language_code": "hu",
            "voice_settings": {"stability": 0.5, "similarity_boost": 0.8, "style": 0.0, "use_speaker_boost": True}}
    req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}?output_format=mp3_44100_128",
                                 json.dumps(body).encode(), {"xi-api-key": os.environ["ELEVENLABS_API_KEY"], "Content-Type": "application/json"})
    for attempt in range(4):
        try:
            return urllib.request.urlopen(req, timeout=120).read()
        except Exception as e:  # network hiccup: retry
            if attempt == 3:
                raise
            print("  retry", text, e, flush=True)


if __name__ == "__main__":
    main()
