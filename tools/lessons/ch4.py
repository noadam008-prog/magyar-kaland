# Chapter 4 – "Kalandok a kastélyon kívül", rewritten as connected stories (rules: see README.md).
# New letters: T (tehén, lesson 1) and O (orr, lesson 4).

E = lambda t: {"k": t, "who": "emma"}
P = lambda t: {"k": t, "who": "papa"}
M = lambda t: {"k": t, "who": "mama"}
C = lambda t: {"k": t, "who": "cica"}
K = lambda t: {"k": t, "who": "kutya"}


def rep(text, **kw):
    return {"t": "repeat", "lines": ["mondd", text], "clip": text, **kw}


def ask(q, a, **kw):
    return {"t": "ask", "lines": [q], "clip": a, **kw}


GATE = {"id": "gate", "x": 0.5, "y": 0.36, "s": 0.5}
ANIMALS = [{"id": "lo", "x": 0.14, "sz": 0.62}, {"id": "tehen", "x": 0.38, "sz": 0.62}, {"id": "malac", "x": 0.62, "sz": 0.62}, {"id": "kacsa", "x": 0.86, "sz": 0.62}]
WINTER3 = ["sapka", "sal", "kesztyu"]

LESSONS = [
# 1 ------------------------------------------------------------------ A királyi tanya
# The gate was left open and the animals ran away: find them, take them home, label the stalls, shut the gate.
{"id": "tanya", "beats": [
    {"t": "tap", "place": "gate", "cast": [{"id": "emma", "x": 0.22}, {"id": "cica", "x": 0.8}], "props": [GATE],
     "lines": ["st_tanyara"], "prompt": "st_nyisd_kaput", "target": "gate"},
    {"t": "say", "place": "farm", "cast": [{"id": "emma", "x": 0.25, "act": "sad"}, {"id": "cica", "x": 0.75}], "props": [],
     "lines": ["st_elszaladtak", {"k": "st_segitunk", "who": "cica"}]},
    rep("st_segitunk"),
    {"t": "seek", "place": "farm", "cast": [], "props": [], "lines": ["Hol vannak az állatok? Hallgasd a hangjukat!"],
     "spots": [{"e": "🌳", "x": 0.15, "y": 0.62, "s": 0.28, "hide": "lo"}, {"e": "🌾", "x": 0.85, "y": 0.64, "s": 0.24, "hide": "kacsa"}, {"e": "🚜", "x": 0.5, "y": 0.7, "s": 0.28, "hide": "tehen"}, {"e": "🌳", "x": 0.28, "y": 0.88, "s": 0.22}, {"e": "🌾", "x": 0.72, "y": 0.88, "s": 0.24, "hide": "malac"}],
     "order": ["lo", "tehen", "malac", "kacsa"], "say": {"lo": "st_hang_lo", "tehen": "st_hang_tehen", "malac": "st_hang_malac", "kacsa": "st_hang_kacsa"}},
    ask("Mit mond a tehén?", "A tehén azt mondja: mú!", place="farm", cast=[{"id": "emma", "x": 0.2}, {"id": "tehen", "x": 0.7}], props=[]),
    rep("A kacsa azt mondja: háp, háp!", cast=[{"id": "emma", "x": 0.2}, {"id": "kacsa", "x": 0.7}]),
    {"t": "home", "place": "farm", "cast": [{"id": "cica", "x": 0.85, "sz": 0.6}], "props": [{"id": "barn", "e": " ", "x": 0.5, "y": 0.6, "s": 0.4}],
     "lines": ["Megvan mind a négy!", "st_vidd_haza"], "items": ["lo", "tehen", "malac", "kacsa"], "target": "barn", "then": {"cast": {"cica": {"act": "happy"}}}},
    {"t": "step", "props": [], "cast": [{"id": "emma", "x": 0.25}, {"id": "cica", "x": 0.75, "act": "happy"}], "lines": [E("Ki hol lakik? Írjunk táblát az istállóra!"), "Tehén. Milyen betűvel kezdődik?"], "step": {"t": "letter", "l": "t", "word": "tehen"}},
    {"t": "step", "lines": ["A malacnak is kell tábla. Rakd ki: malac!"], "step": {"t": "spell", "words": ["malac"], "n": 1}},
    {"t": "find", "place": "farm", "props": [], "cast": ANIMALS, "lines": ["st_ki_van_istalloban"], "prompt": "lhol_tehen", "answer": "tehen", "among": ["lo", "malac", "kacsa"], "reply": ["ltop_tehen"]},
    {"t": "find", "prompt": "lhol_lo", "answer": "lo", "among": ["tehen", "malac", "kacsa"], "reply": ["ltop_lo"]},
    ask("Mit lát Emma?", "ltop_lo"),
    {"t": "step", "lines": ["A ló táblája még üres. Most írd le: ló!"], "step": {"t": "trace", "word": "lo"}},
    {"t": "tap", "place": "gate", "cast": [{"id": "emma", "x": 0.22}, {"id": "cica", "x": 0.8}], "props": [GATE],
     "lines": ["Mindenki otthon van. Most ne felejtsük el a kaput!"], "prompt": "Csukd be a kaput!", "target": "gate",
     "then": {"cast": {"emma": {"act": "happy"}, "cica": {"act": "happy"}}}},
    rep("Becsuktuk a kaput."),
    {"t": "reward", "lines": ["st_kaptal_csizma"]},
]},

# 2 ------------------------------------------------------------------ A cica játékai
# The cat made a mess (and dragged food in): label the toy box, sort, give Emma her ball, drum and dance.
{"id": "jatek", "beats": [
    {"t": "say", "place": "playroom", "cast": [{"id": "emma", "x": 0.2, "act": "sad"}],
     "props": [{"id": "p1", "e": "⚽", "x": 0.5, "y": 0.7, "s": 0.1}, {"id": "p2", "e": "🧱", "x": 0.68, "y": 0.78, "s": 0.1}, {"id": "p3", "e": "🪀", "x": 0.85, "y": 0.66, "s": 0.09}, {"id": "p4", "e": "🥁", "x": 0.4, "y": 0.84, "s": 0.1}],
     "lines": ["st_rendetlenseg"]},
    {"t": "pet", "cast": [{"id": "emma", "x": 0.22}, {"id": "cica", "x": 0.7, "act": "sad"}], "props": [{"id": "p1", "e": "⚽", "x": 0.88, "y": 0.84, "s": 0.08}],
     "lines": [{"k": "st_en_voltam", "who": "cica"}, E("Nem baj, cica. Segítek!")], "prompt": "st_simogasd", "who": "cica", "times": 2, "then": {"cast": {"cica": {"act": "happy"}}}},
    ask("Ki csinálta a rendetlenséget?", "A cica csinálta."),
    {"t": "meet", "place": "playroom", "props": [], "cast": [{"id": "labda", "x": 0.14, "sz": 0.6}, {"id": "baba", "x": 0.38, "sz": 0.6}, {"id": "kocka", "x": 0.62, "sz": 0.6}, {"id": "maci", "x": 0.86, "sz": 0.6}],
     "lines": ["Mi van a földön?"], "prompt": "st_erintsd_meg", "who": ["labda", "baba", "kocka", "maci"],
     "say": {"labda": "lnev_labda", "baba": "lnev_baba", "kocka": "lnev_kocka", "maci": "lnev_maci"}, "act": "happy"},
    rep("lnev_labda", place="playroom", cast=[{"id": "emma", "x": 0.18, "sz": 0.62, "act": "happy"}], props=[{"id": "labda", "x": 0.6, "y": 0.4, "s": 0.42}]),
    rep("st_rakjunk_rendet"),
    {"t": "step", "lines": ["A játékok a dobozba mennek. Írjunk rá címkét!", "Rakd ki: labda!"], "step": {"t": "spell", "words": ["labda"], "n": 1}},
    {"t": "sort", "props": [], "lines": ["A cica ételt is behozott! Mi játék és mi étel?"],
     "bins": [{"world": "jatek", "icon": "labda", "items": ["labda", "baba", "kocka"]}, {"world": "etel", "icon": "kenyer", "items": ["kifli", "kenyer", "leves"]}]},
    {"t": "find", "place": "playroom", "props": [], "cast": [{"id": "emma", "x": 0.15, "sz": 0.85}, {"id": "dob", "x": 0.42, "sz": 0.6}, {"id": "labda", "x": 0.64, "sz": 0.6}, {"id": "baba", "x": 0.86, "sz": 0.6}],
     "lines": ["Rend van!", "st_emma_jatszani", "ltop_labda"], "prompt": "lhol_labda", "answer": "labda", "among": ["dob", "baba"],
     "then": {"cast": {"emma": {"act": "happy"}}}, "reply": [{"k": "st_koszonom", "who": "emma"}]},
    ask("Mit kér Emma?", "ltop_labda"),
    {"t": "pet", "place": "playroom", "props": [], "cast": [{"id": "cica", "x": 0.18, "sz": 0.8}, {"id": "dob", "x": 0.5, "sz": 0.7}, {"id": "maci", "x": 0.82, "sz": 0.8}],
     "lines": [C("Miau! Én zenét szeretnék! Ott a dob!")], "prompt": "st_dobolj", "who": "dob", "times": 3,
     "then": {"cast": {"cica": {"act": "dance"}, "maci": {"act": "dance"}}}, "reply": ["st_mindenki_tancol"]},
    rep("st_mindenki_tancol"),
    {"t": "step", "lines": ["Játék után a dob is a helyére megy.", "Írd a polcra a nevét: dob!"], "step": {"t": "trace", "word": "dob"}},
    ask("Rend van a szobában?", "Igen, rend van."),
    {"t": "reward", "lines": ["st_kaptal_taska"]},
]},

# 3 ------------------------------------------------------------------ Utazás a tengerhez
# A trip: name on the suitcase, choose the train, buy a ticket, look around at the sea, go home by bus.
{"id": "jarmu", "beats": [
    {"t": "tap", "place": "gate", "cast": [{"id": "papa", "x": 0.15}, {"id": "emma", "x": 0.38}, {"id": "mama", "x": 0.62}, {"id": "cica", "x": 0.85, "sz": 0.8}], "props": [{"id": "bag", "e": "🧳", "x": 0.5, "y": 0.3, "s": 0.2}],
     "lines": ["st_tengerhez"], "prompt": "st_erintsd_borondot", "target": "bag", "then": {"cast": {"emma": {"act": "wave"}, "cica": {"act": "happy"}}}},
    rep("st_tengerhez"),
    {"t": "step", "lines": [M("Kié ez a bőrönd? Írjuk rá a nevét!"), "Rakd ki: Emma!"], "step": {"t": "spell", "words": ["emma"], "n": 1}},
    {"t": "meet", "place": "station", "props": [], "cast": [{"id": "auto", "x": 0.14, "sz": 0.6}, {"id": "busz", "x": 0.38, "sz": 0.6}, {"id": "bicikli", "x": 0.62, "sz": 0.6}, {"id": "vonat", "x": 0.86, "sz": 0.6}],
     "lines": ["Itt az állomás. Mennyi jármű! Mi ez?"], "prompt": "st_erintsd_meg", "who": ["auto", "busz", "bicikli", "vonat"],
     "say": {"auto": "lnev_auto", "busz": "lnev_busz", "bicikli": "lnev_bicikli", "vonat": "lnev_vonat"}, "act": "drive"},
    rep("lnev_vonat"),
    {"t": "step", "lines": ["A tenger messze van. Vonatjegyet veszünk!", "Írjuk a jegyre. Rakd ki: vonat!"], "step": {"t": "spell", "words": ["vonat"], "n": 1}},
    {"t": "find", "place": "station", "cast": [{"id": "auto", "x": 0.18, "sz": 0.7}, {"id": "vonat", "x": 0.5, "sz": 0.7}, {"id": "busz", "x": 0.82, "sz": 0.7}],
     "lines": ["Megvan a jegy. Mire szállunk fel?"], "prompt": "lhol_vonat", "answer": "vonat", "among": ["auto", "busz"], "then": {"cast": {"vonat": {"act": "drive"}}}, "reply": ["st_tutu"]},
    ask("st_mivel_megyunk", "Vonattal megyünk."),
    {"t": "find", "place": "beach", "cast": [{"id": "bicikli", "x": 0.15, "sz": 0.6}, {"id": "hajo", "x": 0.5, "sz": 0.75, "dy": -0.16}, {"id": "auto", "x": 0.85, "sz": 0.6}],
     "lines": ["Megérkeztünk! Itt a tenger.", "Valami úszik a vízen."], "prompt": "lhol_hajo", "answer": "hajo", "among": ["bicikli", "auto"], "then": {"cast": {"hajo": {"act": "sail"}}}, "reply": ["ltop_hajo"]},
    ask("Mit lát Emma?", "ltop_hajo"),
    {"t": "step", "lines": ["Rajzoljuk le a homokba! Írd a homokba: hajó!"], "step": {"t": "trace", "word": "hajo"}},
    {"t": "find", "place": "beach", "cast": [{"id": "repulo", "x": 0.7, "sz": 0.6, "dy": -0.42}, {"id": "busz", "x": 0.18, "sz": 0.6}, {"id": "hajo", "x": 0.5, "sz": 0.6, "dy": -0.16, "act": "sail"}],
     "lines": ["Hallod? Valami zúg az égen!"], "prompt": "lhol_repulo", "answer": "repulo", "among": ["busz", "hajo"], "then": {"cast": {"repulo": {"act": "fly"}}}, "reply": ["ltop_repulo"]},
    rep("ltop_repulo"),
    {"t": "find", "place": "beach", "cast": [{"id": "auto", "x": 0.18, "sz": 0.62}, {"id": "busz", "x": 0.5, "sz": 0.62}, {"id": "bicikli", "x": 0.82, "sz": 0.62}],
     "lines": ["Este van, ideje hazamenni. A vonat már elment!"], "prompt": "lhol_busz", "answer": "busz", "among": ["auto", "bicikli"], "then": {"cast": {"busz": {"act": "drive"}}}, "reply": ["ltop_busz"]},
    ask("Mivel megyünk haza?", "st_haza_busszal"),
    rep("Viszlát, tenger!"),
    {"t": "reward", "lines": ["st_kaptal_napszemuveg"]},
]},

# 4 ------------------------------------------------------------------ Öltözz fel!
# It snows and Emma is cold: she dresses piece by piece, warms the cat, then they build a snowman.
{"id": "ruha", "beats": [
    {"t": "say", "place": "winter", "cast": [{"id": "emma", "x": 0.3, "act": "sad"}, {"id": "cica", "x": 0.7, "act": "sad"}], "props": [], "lines": ["w_esik_a_ho", {"k": "st_brr", "who": "emma"}]},
    rep("st_brr"),
    ask("Mi esik odakint?", "w_esik_a_ho"),
    {"t": "meet", "place": "winter", "cast": [{"id": "sapka", "x": 0.14, "sz": 0.55}, {"id": "sal", "x": 0.38, "sz": 0.55}, {"id": "kesztyu", "x": 0.62, "sz": 0.55}, {"id": "kabat", "x": 0.86, "sz": 0.55}],
     "lines": ["Öltözzünk fel melegen! Mi van a szekrényben?"], "prompt": "st_erintsd_meg", "who": ["sapka", "sal", "kesztyu", "kabat"],
     "say": {"sapka": "lnev_sapka", "sal": "lnev_sal", "kesztyu": "lnev_kesztyu", "kabat": "lnev_kabat"}, "act": "happy"},
    {"t": "step", "lines": ["Kié a sapka? Írjuk bele a nevét. Rakd ki: Emma!"], "step": {"t": "spell", "words": ["emma"], "n": 1}},
    {"t": "drag", "place": "winter", "cast": [{"id": "emma", "x": 0.72, "act": "sad"}], "lines": ["ltopmit_ruha"], "prompt": "st_add_ra_sapka", "items": ["sapka", "cipo", "zokni"], "answer": "sapka", "to": "emma",
     "then": {"cast": {"emma": {"wear": ["sapka"], "act": "idle"}}}, "reply": ["ltop_sapka"]},
    {"t": "drag", "lines": [E("Még fázik a nyakam!")], "prompt": "st_add_ra_sal", "items": ["kabat", "sal", "sapka"], "answer": "sal", "to": "emma", "then": {"cast": {"emma": {"wear": ["sapka", "sal"]}}}, "reply": ["ltop_sal"]},
    rep("ltop_sal"),
    {"t": "drag", "lines": [E("És fázik a kezem!")], "prompt": "st_add_ra_kesztyu", "items": ["zokni", "cipo", "kesztyu"], "answer": "kesztyu", "to": "emma",
     "then": {"cast": {"emma": {"wear": ["sapka", "sal", "kesztyu"], "act": "happy"}}}, "reply": ["ltop_kesztyu"]},
    ask("ltopmit_ruha", "ltop_kesztyu"),
    {"t": "say", "cast": [{"id": "emma", "x": 0.2, "wear": WINTER3}, {"id": "cica", "x": 0.72, "act": "sad"}], "lines": [E("Én már nem fázom!"), C("Miau! Brrr!")]},
    ask("Ki fázik még?", "st_cica_fazik"),
    {"t": "drag", "lines": ["st_cica_fazik"], "prompt": "st_add_ra_sal", "items": ["cipo", "sal", "sapka"], "answer": "sal", "to": "cica",
     "then": {"cast": {"cica": {"wear": ["sal"], "act": "happy"}}}, "reply": [{"k": "st_miau_koszonom", "who": "cica"}]},
    {"t": "grow", "place": "snow", "cast": [{"id": "emma", "x": 0.18, "wear": WINTER3}, {"id": "cica", "x": 0.85, "sz": 0.7, "wear": ["sal"]}], "props": [{"id": "snowman", "e": "⚪", "x": 0.52, "y": 0.58, "s": 0.12}],
     "lines": ["Most már mehetünk a hóba!", "st_hoember_epit"], "prompt": "st_erintsd_havat", "target": "snowman", "stages": ["⚪", "⛄", "☃️"],
     "then": {"cast": {"emma": {"act": "happy"}, "cica": {"act": "happy"}}}, "reply": ["w_hoember"]},
    {"t": "step", "lines": ["A hóember répát kap orrnak.", "Orr. Milyen betűvel kezdődik?"], "step": {"t": "letter", "l": "o", "word": "orr"}},
    {"t": "step", "lines": ["Írjuk a hóba a hóember mellé: hó!"], "step": {"t": "trace", "word": "ho"}},
    rep("Szép nagy hóember!"),
    {"t": "reward", "lines": ["st_kaptal_teli_kabat"]},
]},

# 5 ------------------------------------------------------------------ A nagy bál
# The guests arrive: place cards, a snack for papa, a balloon, the cat goes missing before the dance.
{"id": "nagy_kaland", "beats": [
    {"t": "say", "place": "ballroom_c", "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "cica", "x": 0.7, "act": "happy"}], "props": [], "lines": ["st_nagy_bal"]},
    rep("st_nagy_bal"),
    {"t": "meet", "lines": ["st_vendegek", "Ki jött el?"], "prompt": "st_erintsd_meg",
     "cast": [{"id": "papa", "x": 0.1, "sz": 0.62}, {"id": "mama", "x": 0.27, "sz": 0.62}, {"id": "kutya", "x": 0.44, "sz": 0.62}, {"id": "maci", "x": 0.6, "sz": 0.62}, {"id": "lo", "x": 0.76, "sz": 0.62}, {"id": "kacsa", "x": 0.91, "sz": 0.62}],
     "who": ["papa", "mama", "kutya", "maci", "lo", "kacsa"],
     "say": {"papa": "lnev_papa", "mama": "lnev_mama", "kutya": "lnev_kutya", "maci": "lnev_maci", "lo": "st_hang_lo", "kacsa": "st_hang_kacsa"}, "act": "wave"},
    ask("Ki mondja: háp, háp?", "A kacsa mondja."),
    {"t": "step", "lines": ["Ki hova ül? Írjunk névkártyát az asztalra!", "Rakd ki: ló!"], "step": {"t": "spell", "words": ["lo"], "n": 1}},
    {"t": "step", "lines": ["A kacsa is kap kártyát. Írd le: kacsa!"], "step": {"t": "trace", "word": "kacsa"}},
    {"t": "drag", "cast": [{"id": "papa", "x": 0.14, "sz": 0.74}, {"id": "mama", "x": 0.38, "sz": 0.74}, {"id": "kutya", "x": 0.62, "sz": 0.74}, {"id": "maci", "x": 0.86, "sz": 0.74}],
     "lines": [P("Leültünk. Én megéheztem!"), "ladj_1_alma_papa"], "prompt": "st_vidd_oda", "items": ["banan", "alma", "keksz"], "answer": "alma", "to": "papa", "tos": ["papa", "mama", "kutya", "maci"],
     "then": {"cast": {"papa": {"act": "happy"}}}, "reply": [{"k": "st_koszonom", "who": "papa"}]},
    rep("Tessék, papa!"),
    {"t": "find", "cast": [{"id": "emma", "x": 0.22}],
     "props": [{"id": "lufi_kek", "x": 0.2, "y": 0.2, "s": 0.2, "say": "c_kek", "label": "lufi"}, {"id": "lufi_piros", "x": 0.45, "y": 0.28, "s": 0.2, "say": "c_piros", "label": "lufi"}, {"id": "lufi_sarga", "x": 0.68, "y": 0.18, "s": 0.2, "say": "c_sarga", "label": "lufi"}, {"id": "lufi_zold", "x": 0.86, "y": 0.32, "s": 0.2, "say": "c_zold", "label": "lufi"}],
     "lines": ["st_lufi_a_balra", "A cica a pirosat kéri."], "prompt": "qc_piros", "answer": "lufi_piros", "then": {"props": []}},
    ask("Milyen színű a cica lufija?", "A lufi piros.", props=[{"id": "lufi_piros", "x": 0.55, "y": 0.25, "s": 0.3, "say": "c_piros", "label": "lufi"}]),
    {"t": "seek", "place": "ballroom_c", "cast": [], "props": [], "lines": ["De hol a cica? Nem jött a lufiért!", "st_hol_cica_tanc"],
     "spots": [{"e": "🎁", "x": 0.2, "y": 0.72, "s": 0.24, "hide": "maci"}, {"e": "🪴", "x": 0.5, "y": 0.68, "s": 0.26}, {"e": "🛋️", "x": 0.8, "y": 0.72, "s": 0.28, "hide": "cica"}],
     "order": ["cica"], "say": {"cica": "st_miau"}},
    ask("Hol volt a cica?", "A kanapé mögött volt.", cast=[{"id": "emma", "x": 0.3}, {"id": "cica", "x": 0.7, "act": "happy"}]),
    {"t": "step", "lines": ["Megvan a cica, jöhet a zene! A maci dobol.", "Írjuk a dobjára. Rakd ki: dob!"], "step": {"t": "spell", "words": ["dob"], "n": 1}},
    {"t": "meet", "place": "ballroom_c", "props": [], "lines": ["st_tancoljunk"], "prompt": "st_erintsd_meg",
     "cast": [{"id": "papa", "x": 0.12, "sz": 0.7}, {"id": "emma", "x": 0.38}, {"id": "cica", "x": 0.64, "sz": 0.85}, {"id": "mama", "x": 0.88, "sz": 0.7}],
     "who": ["emma", "cica", "papa", "mama"], "act": "dance", "reply": ["st_mindenki_tancol"]},
    rep("st_mindenki_tancol"),
    {"t": "say", "night": True, "cast": [{"id": "emma", "x": 0.35, "act": "sleep"}, {"id": "cica", "x": 0.68, "sz": 0.8, "act": "sleep"}], "lines": ["st_vege_bal"]},
    rep("Jó éjt, cica!"),
    {"t": "reward", "night": False, "lines": ["st_kaptal_bali_ruha", "st_legugyesebb"]},
]},
]
