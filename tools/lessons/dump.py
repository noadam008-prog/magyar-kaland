"""Print the original lessons of a chapter, with every audio key resolved to its Hungarian text.

    python3 tools/lessons/dump.py ch2      # from the repo root
"""
import ast, json, re, sys
import build


def main():
    src = build.git_show(build.BASE, "app.js")
    lines = src.split("\n")
    head = "__d(function(a,t,e,m,_,s,l){_.exports="
    data, _ = json.JSONDecoder().raw_decode(next(l for l in lines if l.startswith(head) and '"lessons"' in l[:400000])[len(head):])
    txt = next(l for l in lines if l.startswith("__d(function(a,_,e,l,o,t,s){o.exports={st_nyisd_kaput"))
    text = {k: ast.literal_eval(v) for k, v in re.findall(r'[{,]([a-z][a-z0-9_]*):("(?:[^"\\]|\\.)*")', txt)}
    text.update(data.get("say", {}))
    ch = next(c for c in data["chapters"] if c["id"] == sys.argv[1])
    by_id = {l["id"]: l for l in data["lessons"]}
    print(f"# {ch['id']} {ch['title']}")
    used = set()
    for lid in ch["lessons"]:
        les = by_id[lid]
        print(f"\n## {lid} | {les['title']} | intro: {les.get('intro')} | reward: {les.get('reward')}")
        for b in les["beats"]:
            print(json.dumps(b, ensure_ascii=False))
            used |= {m for m in re.findall(r'"([a-z][a-z0-9_]*)"', json.dumps(b)) if m in text}
    print("\n# texts of the audio keys above")
    for k in sorted(used):
        print(f"{k} = {text[k]}")


if __name__ == "__main__":
    main()
