# Chapter 17 – "Vissza a tanyára", rewritten as connected stories (see README.md and ch1.py).
# New letter: TY (tyúk), taught in the first lesson and used again in tyúk and kutya.

E = lambda t: {"k": t, "who": "emma"}
N = lambda t: {"k": t, "who": "nagypapa"}
NP = {"id": "nagypapa", "x": 0.72, "sz": 0.62}


def rep(text, **kw):
    return {"t": "repeat", "lines": ["mondd", text], "clip": text, **kw}


def ask(q, a, **kw):
    return {"t": "ask", "lines": [q], "clip": a, **kw}


def pics(*ids):
    """Picture cards side by side, as the original lessons lay them out."""
    n = len(ids)
    return [{"id": i, "x": (2 * k + 1) / (2 * n), "sz": 0.56} for k, i in enumerate(ids)]


def find(place, ids, prompt, answer, reply, lines=None):
    b = {"t": "find", "place": place, "props": [], "cast": pics(*ids), "prompt": prompt, "answer": answer,
         "among": [i for i in ids if i != answer], "reply": reply}
    if lines:
        b["lines"] = lines
    return b


def trace(word, *lines):
    return {"t": "step", "lines": list(lines), "step": {"t": "trace", "word": word}}


def spell(words, *lines):
    words = [words] if isinstance(words, str) else words
    return {"t": "step", "lines": list(lines), "step": {"t": "spell", "words": words, "n": len(words)}}


LESSONS = [
# 1 ------------------------------------------------------------------ Kukorékol a kakas
{"id": "ch17_kakas", "beats": [
    # Goal: the rooster woke us – fetch three eggs from the hen house so grandpa can make breakfast.
    {"t": "say", "place": "farm", "props": [], "cast": [{"id": "kakas", "x": 0.5, "sz": 0.6}], "lines": ["st17_kukoriku"]},
    ask("Mit mond a kakas?", "Kukurikú!"),
    {"t": "say", "place": "bedroom", "props": [], "cast": [{"id": "emma", "x": 0.35, "act": "sleep"}, {"id": "cica", "x": 0.72, "act": "sleep"}],
     "lines": ["st17_emma_felkel"]},
    {"t": "say", "place": "farm", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, NP],
     "lines": [N("st_jo_reggelt_papa"), N("st17_isten_hozott"), N("Hozzunk tojást reggelire a tyúkólból!")]},
    rep("Jó reggelt, nagypapa!"),
    {"t": "say", "place": "farm", "props": [], "cast": pics("tyukol", "tyuk", "csibe"),
     "lines": [N("Ez a tyúkól. Itt a tyúk és a csibe."), "st17_tyukudvar"]},
    {"t": "step", "lines": ["A tyúkól ajtajára kiírjuk, ki lakik itt."], "step": {"t": "letter", "l": "ty", "word": "tyuk"}},
    {"t": "drag", "place": "farm", "props": [], "cast": [{"id": "tyuk", "x": 0.75, "sz": 0.55}], "lines": ["A tyúkok éhesek. Előbb ők reggeliznek!"],
     "prompt": "st17_mit_eszik_tyuk", "items": ["kukorica", "csoki", "szog"], "answer": "kukorica", "to": "tyuk", "reply": ["st17_tyuk_kukorica"]},
    ask("Mit eszik a tyúk?", "Kukoricát eszik."),
    {"t": "count", "place": "farm", "props": [], "cast": [{"id": "kosar", "x": 0.75, "sz": 0.55}],
     "lines": ["A tyúkok tojtak! Szedj három tojást a kosárba!"], "prompt": "st_tedd_kosarba", "item": "tojas", "to": "kosar", "n": 3,
     "reply": ["Három tojás van a kosárban."]},
    rep("Három tojás van a kosárban."),
    spell("tyuk", "A kosárra címkét írunk.", "Ki tojta a tojást? Rakd ki: tyúk!"),
    find("farm", ["pulyka", "liba", "kiskacsa"], "st17_ki_lubickol", "kiskacsa", ["st17_kiskacsa_lubickol"],
         lines=["Visszük a kosarat a házba. Csobb! Mi volt ez?", N("A liba és a pulyka a parton áll.")]),
    ask("Mit csinál a kiskacsa?", "A kiskacsa lubickol."),
    {"t": "say", "place": "kitchen", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "eat"}, NP],
     "lines": [N("Megsütöm a tojást. Jó étvágyat, Emma!"), "Finom a reggeli!"]},
    find("kitchen", ["csibe", "kakas", "tyuk"], "st17_ki_ebresztett", "kakas", ["st17_kukoriku"],
         lines=[N("Korán keltünk ma, igaz?")]),
    trace("kakas", "Emma lerajzolja a kakast nagypapának.", "Írd a kép alá: kakas!"),
    rep("A kakas ébreszt mindenkit."),
    {"t": "reward", "lines": ["st17_kaptal_ing"]},
]},

# 2 ------------------------------------------------------------------ Lovagolni megyünk
{"id": "ch17_istallo", "beats": [
    # Goal: Emma wants to ride the pony – first it must be fed, brushed and get a new horseshoe.
    {"t": "say", "place": "farm", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, NP], "lines": [N("st17_lovagolni")]},
    rep("st17_lovagolni"),
    {"t": "say", "place": "farm", "props": [], "cast": pics("lo", "csiko", "paci"),
     "lines": ["st17_istalloban", N("Itt a ló, a kis csikó, és ő a te pacid.")]},
    {"t": "say", "place": "farm", "props": [], "cast": pics("csur", "szenakazal"), "lines": [N("Lovaglás előtt a paci enni kap."), "st17_szena_csurben"]},
    {"t": "drag", "place": "farm", "props": [], "cast": [{"id": "paci", "x": 0.75, "sz": 0.55}], "lines": [],
     "prompt": "st17_mit_eszik_lo", "items": ["szena", "kolbasz", "toll"], "answer": "szena", "to": "paci", "reply": ["st17_lo_szena"]},
    {"t": "pet", "place": "farm", "props": [], "cast": [{"id": "paci", "x": 0.5, "sz": 0.7}],
     "lines": ["Jóllakott a paci. Most megkeféljük, hogy szép legyen."], "prompt": "Keféld meg a pacit!", "who": "paci", "times": 3,
     "reply": ["Milyen fényes a szőre!"]},
    {"t": "say", "place": "farm", "props": [{"id": "patko", "x": 0.6, "y": 0.55, "s": 0.26}], "cast": [{"id": "kovacs", "x": 0.25, "sz": 0.62}],
     "lines": ["Jaj! A pacinak hiányzik egy patkója.", "st17_kovacs_patko"]},
    ask("Mit tesz a kovács a ló lábára?", "Új patkót."),
    spell("paci", "Kész a patkó! A paci ajtajára kiírjuk a nevét.", "Rakd ki: paci!"),
    {"t": "say", "place": "farm", "props": [], "cast": [{"id": "emma", "x": 0.45, "act": "happy"}, {"id": "paci", "x": 0.5, "sz": 0.7}],
     "lines": ["st17_emma_lovagol", "st17_gyi_paci"]},
    rep("Gyí, paci!"),
    find("farm", ["lo", "szamar", "csiko"], "st17_ki_mondja_ia", "szamar", ["st17_szamar_iaa"],
         lines=["Emma körbelovagol az udvaron. Valaki hangosan köszön neki!"]),
    rep("st17_szamar_iaa"),
    trace("lo", "Emma lerajzolja, hogyan lovagolt.", "Írd a kép alá: ló!"),
    ask("Mit csináltunk ma?", "Lovagoltunk."),
    {"t": "reward", "lines": ["st17_kaptal_csizma"]},
]},

# 3 ------------------------------------------------------------------ Tehenek, birkák, malacok
{"id": "ch17_tehenek", "beats": [
    # Goal: it is milking time but the stable is empty – find every animal (cow, pigs, sheep) so grandpa can go to work.
    {"t": "say", "place": "farm", "props": [], "cast": [{"id": "emma", "x": 0.3}, NP], "lines": [N("st17_fejes")]},
    {"t": "say", "props": [{"id": "tehenistallo", "x": 0.6, "y": 0.4, "s": 0.42}],
     "cast": [{"id": "emma", "x": 0.18, "sz": 0.62, "act": "sad"}, {"id": "nagypapa", "x": 0.9, "sz": 0.62}],
     "lines": ["Ez a tehénistálló.", N("Jaj, üres az istálló! Hol vannak az állatok?")]},
    {"t": "seek", "place": "farm", "cast": [], "props": [], "lines": ["Elbújtak az állatok. Keresd meg őket!"],
     "spots": [{"e": "🌳", "x": 0.15, "y": 0.62, "s": 0.28}, {"e": "🌾", "x": 0.85, "y": 0.64, "s": 0.24, "hide": "malac"},
               {"e": "🚜", "x": 0.5, "y": 0.7, "s": 0.28, "hide": "tehen"}, {"e": "🌾", "x": 0.3, "y": 0.88, "s": 0.24}],
     "order": ["tehen", "malac"], "say": {"tehen": "st_hang_tehen", "malac": "st_hang_malac"}},
    ask("Mit mond a tehén?", "Múú!"),
    trace("tehen", "Kiírjuk az istálló ajtajára, ki lakik itt.", "Most írd le: tehén!"),
    {"t": "say", "place": "farm", "props": [], "cast": [{"id": "emma", "x": 0.2, "act": "happy"}, {"id": "tehen", "x": 0.65, "sz": 0.6}],
     "lines": ["A tehén visszament a helyére.", "st17_tehen_tej"]},
    rep("A tehén tejet ad."),
    spell("tej", "Megfejjük a tehenet. Tele a kanna!", "Írjuk rá, mi van benne. Rakd ki: tej!"),
    {"t": "say", "place": "farm", "props": [], "cast": [{"id": "bika", "x": 0.6, "sz": 0.7}, {"id": "emma", "x": 0.15, "act": "scared"}],
     "lines": ["De ki áll ott a kerítésnél?", "st17_bika_eros"]},
    ask("Milyen a bika?", "Nagyon erős."),
    {"t": "say", "place": "farm", "props": [], "cast": [{"id": "diszno", "x": 0.35, "sz": 0.6}, {"id": "malac", "x": 0.72, "sz": 0.45}],
     "lines": ["És a kismalac? Ott van a mamájával!", "st17_malac_sar"]},
    {"t": "say", "place": "garden", "props": [], "cast": pics("birka", "barany", "pasztorkutya"), "lines": ["Már csak a birkák hiányoznak.", "st17_legelon"]},
    ask("Ki vigyáz a birkákra?", "A pásztorkutya."),
    {"t": "pet", "place": "garden", "props": [], "cast": [{"id": "barany", "x": 0.5, "sz": 0.6}], "lines": ["st17_birka_bunda"],
     "prompt": "st17_simogasd_baranyt", "who": "barany", "times": 3, "reply": ["st17_puha_bunda"]},
    rep("st17_puha_bunda"),
    {"t": "say", "place": "garden", "props": [{"id": "traktor", "x": 0.62, "y": 0.58, "s": 0.42}], "cast": [{"id": "emma", "x": 0.2}],
     "lines": ["Minden állat megvan. Nagypapa mehet dolgozni.", "st17_traktor_tarcsa", "st17_gyomlalunk"]},
    rep("Nagypapa a traktorral szánt."),
    {"t": "reward", "lines": ["st17_kaptal_patko"]},
]},

# 4 ------------------------------------------------------------------ Kicsi, puha állatok
{"id": "ch17_kisallatok", "beats": [
    # Goal: today Emma feeds the small animals; the puppy leads her to them and then walks her round until evening.
    {"t": "say", "place": "farm", "props": [], "cast": [{"id": "kiskutya", "x": 0.4, "sz": 0.5, "act": "happy"}, {"id": "emma", "x": 0.75, "act": "happy"}],
     "lines": ["Nagypapa azt mondja: ma Emma eteti meg a kis állatokat.", "st17_kiskutya_szalad", "Ő tudja, hol laknak!"]},
    rep("Szia, kiskutya!"),
    {"t": "pet", "place": "farm", "props": [], "cast": [{"id": "kiskutya", "x": 0.5, "sz": 0.6}], "lines": ["st17_kiskutya_farok"],
     "prompt": "Simogasd meg a kiskutyát!", "who": "kiskutya", "times": 3, "reply": ["Vau, vau! Örül a kiskutya."]},
    rep("Ad egy mancsot!"),
    {"t": "say", "place": "farm", "props": [], "cast": pics("nyul", "horcsog", "tengerimalac"),
     "lines": ["A kiskutya a ketrechez szalad. Kik laknak itt?", "Egy nyúl, egy hörcsög és egy tengerimalac.", "st17_kisallatok"]},
    {"t": "drag", "place": "farm", "props": [], "cast": [{"id": "nyul", "x": 0.75, "sz": 0.55}], "lines": ["Éhesek a kis állatok."],
     "prompt": "st17_mit_eszik_nyul", "items": ["sargarepa", "kalapacs", "cukorka"], "answer": "sargarepa", "to": "nyul", "reply": ["st17_nyul_repa"]},
    ask("Mit eszik a nyúl?", "Répát eszik."),
    find("farm", ["horcsog", "tengerimalac", "nyul"], "st17_kinek_tele_pofaja", "horcsog", ["st17_horcsog_pofa"],
         lines=["Magokat is hoztunk. De hova tűntek?"]),
    ask("Ki eszi a magokat?", "A hörcsög eszi."),
    spell("kutya", "Mindenki jóllakott! A kiskutya megmutatja a házát is.", "Nincs rajta név! Rakd ki: kutya!"),
    {"t": "say", "place": "forest", "props": [], "cast": [{"id": "vadasz", "x": 0.3, "sz": 0.62}, {"id": "tacsko", "x": 0.7, "sz": 0.45}],
     "lines": ["A kiskutya ugatni kezd. Ki jön ott?", "st17_vadasz_tacsko"]},
    rep("A kutyája egy tacskó."),
    {"t": "say", "place": "garden", "props": [{"id": "fa", "x": 0.6, "y": 0.42, "s": 0.6}],
     "cast": [{"id": "cica", "x": 0.6, "dy": -0.35, "sz": 0.4, "act": "happy"}, {"id": "eger", "x": 0.2, "sz": 0.3}],
     "lines": ["A tacskó megkergeti a cicát.", "st17_cica_faramaszik"]},
    ask("Hova mászik a cica?", "A fára mászik."),
    {"t": "say", "place": "farm", "props": [], "cast": [{"id": "emma", "x": 0.3}, NP],
     "lines": [N("Este van. Minden állat hazamegy."), N("Ki lakik a tanyán, és ki a vadonban?")]},
    {"t": "sort", "bins": [{"world": "tanya", "icon": "tehen", "items": ["nyul", "eger", "kiskutya"]},
                           {"world": "vadon", "icon": "oroszlan", "items": ["zebra", "pingvin", "bagoly"]}]},
    trace("nyul", "Emma leírja a naplójába, kit etetett ma.", "Írd le: nyúl!"),
    {"t": "reward", "lines": ["st17_kaptal_nyuszi_ful"]},
]},

# 5 ------------------------------------------------------------------ Szüret és este
{"id": "ch17_szuret", "beats": [
    # Goal: harvest day – pick grapes, get flour from the mill and bake a cake; the lost lamb is found while it bakes.
    {"t": "say", "place": "garden", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, NP], "lines": [N("st17_szuret_van"), "st17_szedjuk"]},
    {"t": "drag", "place": "garden", "props": [], "cast": [{"id": "kosar", "x": 0.75, "sz": 0.55}], "lines": [],
     "prompt": "Mit szedünk a kosárba?", "items": ["szolo", "ko", "csiga"], "answer": "szolo", "to": "kosar", "reply": ["A szőlő a kosárban van."]},
    rep("Szedjük a szőlőt!"),
    spell("szolo", "Tele a kosár! Írjuk rá, mi van benne.", "Rakd ki: szőlő!"),
    ask("Mit szedünk ősszel?", "Szőlőt szedünk."),
    {"t": "say", "place": "farm", "props": [{"id": "malom", "x": 0.55, "y": 0.45, "s": 0.5}], "cast": [],
     "lines": ["Nagypapa a búzát is learatta. Elvisszük ide.", "st17_malom"]},
    find("farm", ["malom", "csur", "paraszthaz"], "st17_hol_lesz_liszt", "malom", ["st17_malom_liszt"]),
    ask("Hol lesz a búzából liszt?", "st17_malom_liszt"),
    {"t": "say", "place": "kitchen", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, NP],
     "lines": [N("Itt a friss liszt. Süssünk belőle sütit!")]},
    {"t": "cook", "into": "tal", "mix": True, "steps": [{"item": "liszt", "n": 1, "line": "fz_suti_1"}, {"item": "tojas", "n": 2, "line": "fz_suti_2"},
                                                         {"item": "cukor", "n": 1, "line": "fz_suti_3"}]},
    {"t": "say", "place": "farm", "props": [], "cast": [{"id": "emma", "x": 0.35, "act": "sad"}],
     "lines": ["Amíg sül a süti, kimegyünk az udvarra.", "st17_hany_barany", E("Hívjuk a bárányt!")]},
    rep("Bárány, hol vagy?"),
    {"t": "say", "place": "farm", "props": [{"id": "barany", "x": 0.6, "y": 0.6, "s": 0.28}], "cast": [{"id": "emma", "x": 0.2, "act": "happy"}],
     "lines": ["st17_megvan_barany"]},
    ask("Hol aludt a bárány?", "A szénakazal mögött."),
    trace("barany", "Kap egy névtáblát, hogy el ne vesszen.", "Most írd le: bárány!"),
    {"t": "say", "place": "kitchen", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "eat"}, NP],
     "lines": [N("Megsült a süti! Jó étvágyat!")]},
    {"t": "say", "place": "bedroom", "night": True, "props": [], "cast": [{"id": "nagypapa", "x": 0.3, "sz": 0.62}, {"id": "emma", "x": 0.72, "act": "sleep"}],
     "lines": ["st17_televizio", "st17_eloltja", "st17_jo_ejt_tanya"]},
    rep("st17_jo_ejt_tanya"),
    {"t": "reward", "lines": ["st17_kaptal_koszoru"]},
]},
]
