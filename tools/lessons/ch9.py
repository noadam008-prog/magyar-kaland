# Chapter 9 – "A kertben és az erdőben", rewritten as connected stories.
#
# Same rules as ch1.py (see README.md): one story per lesson, every question answered on the
# next beat, 2-4 ask and 2-5 repeat, at least two writing steps with a story reason, and a
# different main game in neighbouring lessons.
# Second pass: no "touch each card" beats. Each lesson has one goal (comment above it); new things
# are named by a character while they are on screen, or chosen because the story needs them.
# New letters of the chapter: U (lesson 2, uborka), D (lesson 3, darázs), F (lesson 4, fa).

E = lambda t: {"k": t, "who": "emma"}
P = lambda t: {"k": t, "who": "papa"}
M = lambda t: {"k": t, "who": "mama"}
C = lambda t: {"k": t, "who": "cica"}


def rep(text, **kw):
    return {"t": "repeat", "lines": ["mondd", text], "clip": text, **kw}


def ask(q, a, **kw):
    return {"t": "ask", "lines": [q], "clip": a, **kw}


def pics(*ids):
    """Picture cards in a row, spaced like the original lessons."""
    n = len(ids)
    return [{"id": w, "x": (2 * i + 1) / (2 * n), "sz": 0.56} for i, w in enumerate(ids)]


def show(a, b, *ids):
    """Two characters at the edges with the things they are talking about between them."""
    n = len(ids)
    xs = [0.5] if n == 1 else [0.34 + 0.32 * i / (n - 1) for i in range(n)]
    return ([{"id": a, "x": 0.1, "sz": 0.7}] + [{"id": w, "x": round(x, 2), "sz": 0.42} for w, x in zip(ids, xs)]
            + [{"id": b, "x": 0.9, "sz": 0.7}])


def trace(word, *lines):
    return {"t": "step", "lines": list(lines), "step": {"t": "trace", "word": word}}


def spell(word, *lines):
    return {"t": "step", "lines": list(lines), "step": {"t": "spell", "words": [word], "n": 1}}


def letter(l, word, *lines):
    return {"t": "step", "lines": list(lines), "step": {"t": "letter", "l": l, "word": word}}


EC = [{"id": "emma", "x": 0.3}, {"id": "cica", "x": 0.72}]      # Emma and the cat
EP = [{"id": "emma", "x": 0.3}, {"id": "papa", "x": 0.72}]      # Emma and papa
EM = [{"id": "emma", "x": 0.3}, {"id": "mama", "x": 0.72}]      # Emma and mama

LESSONS = [
# 1 ------------------------------------------------------------------ Virágok mamának (game: bouquet)
# Goal: it is mama's birthday - pick flowers, tie a bouquet, write the card and give it to her.
{"id": "ch9_viragok", "beats": [
    {"t": "say", "place": "garden", "props": [], "cast": [{"id": "emma", "x": 0.35, "act": "happy"}, {"id": "cica", "x": 0.72}],
     "lines": ["st9_mama_szulinap", C("Milyen virágok nőnek a kertben?")]},
    {"t": "say", "cast": show("emma", "cica", "rozsa", "tulipan", "narcisz"), "lines": [E("Nézd, cica! Rózsa, tulipán és nárcisz.")]},
    ask("Mi nő a kertben?", "Sok szép virág.", cast=EC, props=[{"id": "virag", "x": 0.5, "y": 0.3, "s": 0.3}]),
    {"t": "say", "cast": EC, "props": [], "lines": [E("Mama a rózsát szereti a legjobban.")]},
    {"t": "find", "place": "garden", "props": [], "cast": pics("tulipan", "rozsa", "szegfu", "narcisz"),
     "prompt": "q_rozsa", "answer": "rozsa", "among": ["tulipan", "szegfu", "narcisz"], "reply": ["st9_rozsa_tuskes"]},
    {"t": "say", "cast": [{"id": "emma", "x": 0.3}, {"id": "cica", "x": 0.72, "act": "sad"}], "props": [],
     "lines": [C("Jaj! Megszúrt a tüske!"), E("Vigyázz, cica! A rózsának tüskéje van.")]},
    rep("st9_rozsa_tuskes"),
    {"t": "say", "cast": show("emma", "cica", "nefelejcs", "szegfu", "szazszorszep"),
     "lines": [E("Egy virág kevés. Kell még a csokorba!"), C("Ott még több virág nő! Mik azok?"), E("Nefelejcs, szegfű és százszorszép.")]},
    {"t": "home", "place": "garden", "cast": [{"id": "emma", "x": 0.86, "sz": 0.62}], "props": [{"id": "viragcsokor", "x": 0.45, "y": 0.6, "s": 0.34}],
     "lines": ["st9_szedjunk_csokrot"], "items": ["rozsa", "tulipan", "nefelejcs"], "ask": True, "target": "viragcsokor"},
    ask("Mit kötöttünk mamának?", "Virágcsokrot kötöttünk.", cast=EC, props=[]),
    trace("virag", E("Írjunk kártyát is a csokorhoz!"), "Írd rá a kártyára: virág!"),
    spell("mama", "A kártya mamának szól. Rakd ki: mama!"),
    {"t": "drag", "place": "garden", "props": [], "cast": [{"id": "mama", "x": 0.75, "act": "idle"}],
     "lines": [M("Sziasztok! Mit hoztatok nekem?")], "prompt": "st9_add_mamanak", "items": ["viragcsokor", "tuske", "ko"], "answer": "viragcsokor", "to": "mama",
     "then": {"cast": {"mama": {"act": "happy"}}}, "reply": [{"k": "st9_koszi_csokor", "who": "mama"}]},
    rep("Boldog születésnapot, mama!"),
    ask("st9_mit_kapott_mama", "Egy szép virágcsokrot."),
    {"t": "pet", "cast": [{"id": "emma", "x": 0.25}, {"id": "mama", "x": 0.7, "act": "happy"}], "props": [],
     "lines": [M("Gyere ide, megölellek!")], "prompt": "st_olelj", "who": "mama", "times": 1, "then": {"cast": {"mama": {"act": "happy"}}}},
    rep("Szeretlek, mama!"),
    {"t": "reward", "lines": ["st9_kaptal_koszoru"]},
]},

# 2 ------------------------------------------------------------------ Kertészkedünk (game: grow a plant)
# Goal: help papa plant the kitchen garden - find the seeds, dig, plant, water, and see Emma's seed grow.
{"id": "ch9_kert", "beats": [
    {"t": "say", "place": "garden", "props": [], "cast": [{"id": "papa", "x": 0.35, "act": "happy"}, {"id": "emma", "x": 0.72}],
     "lines": ["st9_papa_kertesz"]},
    rep("Segítek, papa!"),
    {"t": "say", "cast": show("emma", "papa", "magok", "gyom"),
     "lines": [P("Ez itt a konyhakert."), P("Ide magokat ültetünk. A gyomot kihúzom.")]},
    ask("Hol dolgozik papa?", "A konyhakertben dolgozik.", cast=[{"id": "papa", "x": 0.35}, {"id": "emma", "x": 0.72}], props=[]),
    trace("magok", "Papa zacskóba teszi a magokat, hogy el ne guruljanak.", "Írd rá a zacskóra: magok!"),
    {"t": "say", "place": "garden", "props": [], "cast": show("emma", "papa", "ultetolapat", "locsolokanna", "talicska"),
     "lines": [P("Hozom a szerszámokat."), E("Mik ezek, papa?"), P("Ültetőlapát, locsolókanna és talicska.")]},
    {"t": "tap", "place": "garden", "cast": [{"id": "emma", "x": 0.25}], "props": [{"id": "ultetolapat", "x": 0.65, "y": 0.65, "s": 0.24}],
     "lines": ["Emma kap egy magot. Az ültetőlapáttal ásunk neki helyet."], "prompt": "st9_assunk", "target": "ultetolapat", "reply": ["st9_ultetjuk_magot"]},
    rep("st9_ultetjuk_magot"),
    letter("u", "uborka", "Papa a másik sorba uborkát vet.", "Írjunk rá táblát, hogy tudjuk, mi nő ott!"),
    spell("uborka", "Most rakd ki az egész szót: uborka!"),
    {"t": "say", "place": "garden", "cast": [{"id": "emma", "x": 0.25, "act": "sad"}, {"id": "papa", "x": 0.8}], "props": [],
     "lines": [E("Az én magom még alszik a földben."), P("Szomjas a mag. Adjunk neki vizet!")]},
    {"t": "grow", "place": "garden", "cast": [{"id": "emma", "x": 0.2}], "props": [{"id": "noveny", "e": "🌱", "x": 0.6, "y": 0.66, "s": 0.12}],
     "lines": ["st9_locsoljuk"], "prompt": "st9_erintsd_novenyt", "target": "noveny", "stages": ["🌱", "🌿", "🌻"], "reply": ["st9_kinott"]},
    ask("Mi nőtt ki Emma magjából?", "Egy napraforgó nőtt ki."),
    {"t": "say", "place": "garden", "props": [], "cast": [{"id": "emma", "x": 0.15, "act": "happy"}, {"id": "papa", "x": 0.45}, {"id": "funyiro_gep", "x": 0.8, "sz": 0.5}],
     "lines": [P("Kész a konyhakert! Most lenyírom a füvet.")]},
    ask("Mit csinál papa?", "st9_papa_fuvet_nyir"),
    rep("Szép lett a kertünk!"),
    {"t": "reward", "lines": ["st9_kaptal_kerti_kalap"]},
]},

# 3 ------------------------------------------------------------------ Bogarak (game: bug hunt, seek)
# Goal: a bug hunt for Emma's bug notebook - find the bugs, write them in, and watch out for the wasp.
{"id": "ch9_bogarak", "beats": [
    {"t": "say", "place": "garden", "props": [], "cast": [{"id": "emma", "x": 0.35, "act": "happy"}, {"id": "cica", "x": 0.72}],
     "lines": ["st9_bogarvadaszat"]},
    {"t": "seek", "place": "garden", "cast": [], "props": [], "lines": [],
     "spots": [{"pic": "bokor", "x": 0.2, "y": 0.66, "s": 0.3, "hide": "katica", "line": "st9_katica_a_levelen"}, {"pic": "virag", "x": 0.55, "y": 0.72, "s": 0.24},
               {"pic": "ko", "x": 0.84, "y": 0.8, "s": 0.22, "hide": "giliszta", "line": "st9_giliszta_ko_alatt"}], "order": ["katica", "giliszta"]},
    ask("Hol volt a katica?", "A bokorban volt.", cast=EC),
    spell("katica", E("Rajzoljuk be a bogaras füzetbe!"), "Rakd ki a kép alá a nevét: katica!"),
    {"t": "say", "place": "garden", "props": [], "cast": show("emma", "cica", "mehecske", "pillango"),
     "lines": [C("Nézd! Ott repül valami! Mik ezek?"), E("Egy méhecske és egy pillangó.")]},
    {"t": "find", "place": "garden", "props": [], "cast": pics("legy", "szunyog", "darazs", "pillango"),
     "lines": ["A cica a pillangót szeretné megfogni."], "prompt": "q_pillango", "answer": "pillango", "among": ["legy", "szunyog", "darazs"], "reply": ["st9_pillango_szep"]},
    rep("st9_pillango_szep", cast=EC),
    {"t": "say", "cast": [{"id": "emma", "x": 0.3}, {"id": "cica", "x": 0.72, "act": "sad"}],
     "lines": [C("Elrepült! Túl gyors volt."), E("Keressünk egy lassú állatot!")]},
    {"t": "find", "place": "garden", "props": [], "cast": pics("tucsok", "csiga", "hangya", "szazlabu"),
     "prompt": "st9_ki_lassu", "answer": "csiga", "among": ["tucsok", "hangya", "szazlabu"], "reply": ["st9_csiga_lassu"]},
    ask("Milyen a csiga?", "st9_csiga_lassu", cast=EC),
    trace("csiga", E("A csigát is berajzolom a füzetbe."), "Írd a kép alá: csiga!"),
    {"t": "say", "place": "garden", "props": [], "cast": [{"id": "emma", "x": 0.35, "act": "surprised"}, {"id": "darazs", "x": 0.72, "sz": 0.4}],
     "lines": ["st9_zumm", "st9_darazs_szur"]},
    rep("st9_darazs_szur"),
    letter("d", "darazs", E("Ezt is beírom a füzetbe, hogy mindig vigyázzunk!")),
    ask("Mit csinál a darázs?", "A darázs szúr."),
    {"t": "pet", "place": "garden", "props": [], "cast": [{"id": "emma", "x": 0.3}, {"id": "cica", "x": 0.72, "act": "scared"}],
     "lines": ["Elrepült a darázs. De a cica megijedt."], "prompt": "st_simogasd", "who": "cica", "times": 3, "then": {"cast": {"cica": {"act": "happy"}}}},
    rep("Ne félj, cica!"),
    {"t": "reward", "lines": ["st9_kaptal_szarny"]},
]},

# 4 ------------------------------------------------------------------ Fák és madarak (game: apples and a basket)
# Goal: an autumn walk to fill a basket with treasures for mama (papa's apples and the tit's home on the way).
{"id": "ch9_fak", "beats": [
    {"t": "say", "place": "garden", "props": [], "cast": [{"id": "emma", "x": 0.35}, {"id": "papa", "x": 0.72}],
     "lines": ["st9_osszel", P("Hoztam kosarat. Gyűjtsünk őszi kincseket mamának!")]},
    ask("Milyen évszak van?", "Ősz van."),
    {"t": "say", "cast": show("emma", "papa", "almafa", "szilvafa", "fenyofa"),
     "lines": [E("Mennyi fa! Milyen fák ezek?"), P("Almafa, szilvafa és fenyőfa.")]},
    letter("f", "fa", "Papa térképet rajzol a kertről.", "A fákat is rárajzolja, és odaírja a nevüket."),
    spell("fa", "Most rakd ki a térképre az egész szót: fa!"),
    rep("Sok fa van a kertben.", cast=EP, props=[]),
    {"t": "find", "place": "garden", "props": [], "cast": pics("almafa", "fenyofa", "tolgyfa", "fuzfa"),
     "lines": ["Papa megéhezett. Melyik fán terem alma?"], "prompt": "q_almafa", "answer": "almafa", "among": ["fenyofa", "tolgyfa", "fuzfa"], "reply": ["st9_alma_a_fan"]},
    {"t": "count", "place": "garden", "props": [], "cast": [{"id": "emma", "x": 0.25}, {"id": "papa", "x": 0.75}],
     "lines": [P("Éhes vagyok! Két almát kérek.")], "prompt": "Adj papának két almát!", "item": "alma", "to": "papa", "n": 2,
     "then": {"cast": {"papa": {"act": "eat"}}}, "reply": [P("Köszönöm, Emma!")]},
    ask("Hány almát kért papa?", "Két almát kért."),
    {"t": "say", "cast": [{"id": "emma", "x": 0.25, "act": "happy"}, {"id": "papa", "x": 0.75}],
     "lines": ["st9_kincsek_a_fold", E("Ezt mind hazavisszük mamának!")]},
    {"t": "home", "place": "garden", "cast": [{"id": "emma", "x": 0.86, "sz": 0.62}], "props": [{"id": "kosar", "x": 0.45, "y": 0.6, "s": 0.34}],
     "lines": ["st9_gyujtsuk_ossze"], "items": ["makk", "toboz", "falevel"], "ask": True, "target": "kosar"},
    ask("Mit gyűjtöttünk a kosárba?", "Makkot és tobozt."),
    spell("makk", "Írjuk rá a kosárra, mi van benne!", "Rakd ki: makk!"),
    {"t": "say", "place": "garden", "props": [], "cast": EP, "lines": [P("Pszt! Hallod? Csip-csip!"), E("Kik laknak a fán?")]},
    {"t": "seek", "place": "garden", "cast": [], "props": [], "lines": ["st9_ki_lakik"],
     "spots": [{"pic": "odu", "x": 0.25, "y": 0.5, "s": 0.26, "hide": "cinke", "line": "st9_cinke_oduban"}, {"pic": "feszek", "x": 0.62, "y": 0.42, "s": 0.26},
               {"pic": "bokor", "x": 0.84, "y": 0.78, "s": 0.26}], "order": ["cinke"]},
    rep("st9_cinke_oduban", cast=EP),
    {"t": "say", "cast": EP, "lines": [P("Sötétedik. Vigyük haza a kincseket!")]},
    rep("Szia, cinke!"),
    {"t": "say", "place": "garden", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "mama", "x": 0.72, "act": "happy"}],
     "lines": [E("Nézd, mama! Kincseket hoztunk neked."), M("De szép őszi kincsek! Köszönöm!")]},
    {"t": "reward", "lines": ["st9_kaptal_level_ruha"]},
]},

# 5 ------------------------------------------------------------------ Az erdőben (game: find the cat, seek)
# Goal: on the forest hike the cat runs ahead and disappears - follow the tracks and find it.
{"id": "ch9_erdo", "beats": [
    {"t": "say", "place": "forest", "props": [], "cast": [{"id": "emma", "x": 0.25}, {"id": "cica", "x": 0.5, "act": "run"}, {"id": "papa", "x": 0.78}],
     "lines": [{"k": "st9_kirandulunk", "who": "papa"}]},
    rep("st9_kirandulunk"),
    ask("Kivel kirándul Emma?", "Papával kirándul."),
    {"t": "say", "lines": ["A cica előreszalad az ösvényen."]},
    trace("erdo", "Papa térképet rajzol, hogy ne tévedjünk el.", "Írd rá a térképre: erdő!"),
    {"t": "say", "place": "forest", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "sad"}, {"id": "papa", "x": 0.7}],
     "lines": [E("Jaj! Eltűnt a cica!"), P("Előreszaladt. Keressünk nyomokat!"), "st9_mi_van_foldon"]},
    {"t": "find", "place": "forest", "props": [], "cast": pics("moha", "kavics", "gomba", "ko"),
     "lines": ["Emma lát egy szép piros gombát."], "prompt": "q_gomba", "answer": "gomba", "among": ["moha", "kavics", "ko"], "reply": ["st9_gomba_ne_edd"]},
    ask("Szabad megenni a gombát?", "Nem szabad megenni.", cast=EP),
    trace("gomba", P("Tegyünk ki táblát a többi gyereknek!"), "Írd rá a táblára: gomba!"),
    {"t": "say", "place": "forest", "props": [], "cast": [{"id": "emma", "x": 0.2}, {"id": "papa", "x": 0.45}, {"id": "patak", "x": 0.8, "sz": 0.5}],
     "lines": [P("Nézd, cicanyomok a gomba mellett!"), P("A patakhoz vezetnek.")]},
    {"t": "seek", "place": "forest", "cast": [], "props": [], "lines": ["A cica elbújt a patak partján. Keresd meg!"],
     "spots": [{"pic": "ko", "x": 0.2, "y": 0.78, "s": 0.24}, {"pic": "virag", "x": 0.52, "y": 0.72, "s": 0.24},
               {"pic": "bokor", "x": 0.82, "y": 0.66, "s": 0.3, "hide": "cica"}], "order": ["cica"], "say": {"cica": "st_miau"}},
    ask("Hol bújt el a cica?", "A bokor mögött.", cast=[{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "cica", "x": 0.72}]),
    spell("cica", E("Írjuk rá a nyakörvére a nevét, hogy ne vesszen el!"), "Rakd ki: cica!"),
    {"t": "say", "place": "forest", "props": [], "cast": [{"id": "cica", "x": 0.4, "act": "run"}, {"id": "patak", "x": 0.75, "sz": 0.5}],
     "lines": ["st9_cica_atugrik"]},
    rep("st9_cica_atugrik"),
    {"t": "pet", "place": "forest", "props": [], "cast": [{"id": "emma", "x": 0.3}, {"id": "cica", "x": 0.72, "act": "sad"}],
     "lines": [C("Bocsánat, hogy elszaladtam!")], "prompt": "st_simogasd", "who": "cica", "times": 3, "then": {"cast": {"cica": {"act": "happy"}}}},
    rep("Megvan a cica!"),
    {"t": "reward", "lines": ["st9_kaptal_gomba_kalap"]},
]},

# 6 ------------------------------------------------------------------ Táborozunk (game: torn map, puzzle)
# Goal: make camp for the night - mend the map, find the spot, put up the tent, light the fire, go to sleep.
{"id": "ch9_tabor", "beats": [
    {"t": "say", "place": "forest", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "papa", "x": 0.7}],
     "lines": ["st9_taborozunk", P("Nézzük meg a térképen a táborhelyet!")]},
    {"t": "say", "cast": [{"id": "emma", "x": 0.3, "act": "sad"}, {"id": "papa", "x": 0.7}],
     "lines": [E("Jaj! Elszakadt a térkép!"), P("Semmi baj. Rakjuk össze!")]},
    {"t": "puzzle", "pic": "pz_ch9_tabor", "name": "tabor"},
    ask("Hol táborozunk?", "Az erdőben táborozunk.", cast=EP),
    rep("st9_taborozunk"),
    {"t": "tap", "place": "forest", "cast": [{"id": "papa", "x": 0.25}], "props": [{"id": "sator", "x": 0.62, "y": 0.6, "s": 0.38}],
     "lines": [P("Megvan a táborhely! Itt jó lesz.")], "prompt": "st9_allitsuk_fel", "target": "sator", "reply": ["st9_all_a_sator"]},
    rep("st9_all_a_sator"),
    spell("sator", P("Írjunk táblát a sátor elé!"), "Rakd ki: sátor!"),
    {"t": "say", "place": "forest", "cast": [{"id": "emma", "x": 0.15}, {"id": "papa", "x": 0.86}], "props": [{"id": "tuz", "x": 0.5, "y": 0.62, "s": 0.3}],
     "lines": [P("Fázom. Rakjunk tábortüzet!"), "st9_tabortuz"]},
    ask("Mi száll fel a tűzből?", "A füst száll fel."),
    trace("tuz", P("A tűz forró! Tegyünk ki táblát."), "Írd rá a táblára: tűz!"),
    {"t": "drag", "lines": [P("Megéheztem. Süssünk kenyeret a tűznél!")], "prompt": "Adj papának kenyeret!", "items": ["kenyer", "ko", "makk"], "answer": "kenyer", "to": "papa",
     "then": {"cast": {"papa": {"act": "eat"}}}, "reply": [P("De finom a sült kenyér!")]},
    {"t": "say", "place": "forest", "night": True, "cast": [{"id": "emma", "x": 0.15}, {"id": "papa", "x": 0.86, "act": "sing"}],
     "lines": ["st9_este_a_tuznel"]},
    ask("Mit csinálunk este a tűznél?", "Énekelünk a tűznél."),
    {"t": "say", "cast": [{"id": "emma", "x": 0.15}, {"id": "papa", "x": 0.86}], "lines": [P("Késő van. Bújjunk be a sátorba!")]},
    rep("Jó éjszakát, papa!"),
    {"t": "reward", "lines": ["st9_kaptal_zseblampa"]},
]},

# 7 ------------------------------------------------------------------ A játszótéren (game: swing, pet)
# Goal: an afternoon at the playground - Emma wants the swing, the cat wants the slide but is afraid.
{"id": "ch9_jatszoter", "beats": [
    {"t": "say", "place": "park", "night": False, "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "mama", "x": 0.72}],
     "lines": ["st9_parkba_megyunk"]},
    spell("park", M("Itt a kapu. Egy tábla van rajta."), "Rakd ki, mi van ráírva: park!"),
    rep("Megjöttünk a parkba!"),
    {"t": "say", "place": "park", "props": [], "cast": show("emma", "mama", "hinta", "csuszda", "homokozo"),
     "lines": [E("Hú! Mennyi játék! Mik ezek?"), M("Hinta, csúszda és homokozó.")]},
    ask("Mi van a játszótéren?", "Hinta és csúszda.", cast=EM),
    {"t": "find", "place": "park", "props": [], "cast": pics("hinta", "pad", "homok"),
     "lines": ["Emma hintázni szeretne."], "prompt": "q_hinta", "answer": "hinta", "among": ["pad", "homok"], "reply": ["Itt a hinta! Ülj fel!"]},
    {"t": "pet", "place": "park", "props": [], "cast": [{"id": "hinta", "x": 0.5, "sz": 0.7}], "lines": [], "prompt": "st9_hintazz", "who": "hinta", "times": 3, "reply": ["st9_magasra"]},
    rep("st9_magasra"),
    {"t": "say", "place": "park", "props": [], "cast": EC, "lines": [C("Én is játszani akarok! Csúszni szeretnék.")]},
    {"t": "find", "place": "park", "props": [], "cast": pics("homokozo", "korhinta", "maszoka", "csuszda"),
     "prompt": "q_csuszda", "answer": "csuszda", "among": ["homokozo", "korhinta", "maszoka"], "reply": ["Itt a csúszda!"]},
    {"t": "say", "place": "park", "props": [], "cast": [{"id": "emma", "x": 0.3}, {"id": "cica", "x": 0.72, "act": "scared"}],
     "lines": [C("Jaj, de magas! Félek."), E("Ne félj, cica! Fogom a mancsod.")]},
    rep("st9_csusszunk"),
    ask("Ki félt a csúszdán?", "A cica félt."),
    trace("hinta", E("Most menjünk a homokozóba! Írjunk a homokba!"), "Írd a homokba: hinta!"),
    {"t": "say", "place": "park", "props": [], "cast": [{"id": "emma", "x": 0.2}, {"id": "mama", "x": 0.5}, {"id": "pad", "x": 0.82, "sz": 0.5}],
     "lines": [M("Elfáradtam. Leülök a padra.")]},
    spell("pad", E("Ezt is leírom a homokba!"), "Rakd ki: pad!"),
    ask("Hol ül mama?", "Mama a padon ül."),
    {"t": "say", "lines": [M("Későre jár. Menjünk haza!")]},
    rep("Holnap is eljövünk!"),
    {"t": "reward", "lines": ["st9_kaptal_rozsaszin_cipo"]},
]},

# 8 ------------------------------------------------------------------ A mezőn (game: the hiding ground squirrel, seek)
# Goal: a walk on the meadow - follow the ground squirrel, draw the sunflower for mama, then home to rest.
{"id": "ch9_mezo", "beats": [
    {"t": "say", "place": "farm", "props": [], "cast": show("emma", "cica", "buza", "buzavirag"),
     "lines": ["st9_a_mezon", C("De szép itt! Mi minden van a mezőn?"), E("Búza és kék búzavirág.")]},
    rep("st9_a_mezon", cast=[{"id": "emma", "x": 0.3}, {"id": "cica", "x": 0.7}]),
    {"t": "seek", "place": "farm", "cast": [], "props": [], "lines": ["Nézd! Ott szalad egy ürge!", "Az ürge elbújt. Keresd meg!"],
     "spots": [{"pic": "virag", "x": 0.2, "y": 0.72, "s": 0.24}, {"pic": "ko", "x": 0.52, "y": 0.8, "s": 0.22},
               {"pic": "bokor", "x": 0.82, "y": 0.66, "s": 0.3, "hide": "urge", "line": "st9_urge_bokorban"}], "order": ["urge"]},
    ask("Hol bújt el az ürge?", "A bokorban bújt el.", cast=[{"id": "emma", "x": 0.3}, {"id": "cica", "x": 0.7}]),
    {"t": "find", "place": "farm", "props": [], "cast": pics("buza", "nad", "napraforgo", "buzavirag"),
     "lines": ["Az ürge most egy nagy sárga virág alá szaladt."], "prompt": "q_napraforgo", "answer": "napraforgo", "among": ["buza", "nad", "buzavirag"], "reply": ["st9_napraforgo_nap"]},
    rep("st9_napraforgo_nap", cast=[{"id": "emma", "x": 0.3}, {"id": "cica", "x": 0.7}]),
    spell("nap", E("Lerajzolom mamának a napraforgót és a napot."), "Rakd ki a rajz fölé: nap!"),
    {"t": "say", "place": "farm", "props": [], "cast": [{"id": "emma", "x": 0.2}, {"id": "cica", "x": 0.48, "act": "scared"}, {"id": "madarijeszto", "x": 0.82, "sz": 0.6}],
     "lines": [C("Jaj! Ott áll valaki! Félek!"), E("Ne félj! Ez csak egy madárijesztő.")]},
    ask("Ki áll a mezőn?", "Egy madárijesztő áll ott."),
    {"t": "say", "cast": [{"id": "emma", "x": 0.3}, {"id": "cica", "x": 0.7}],
     "lines": [C("Menjünk inkább haza!")]},
    {"t": "say", "place": "garden", "props": [], "cast": show("emma", "cica", "kapu"),
     "lines": ["st9_a_haz_elott", E("Megjöttünk! Itt a kapu.")]},
    spell("kapu", "Emma táblát tesz a kapura, hogy mindig hazataláljunk.", "Rakd ki: kapu!"),
    {"t": "pet", "place": "garden", "props": [], "cast": [{"id": "labtorlo", "x": 0.5, "sz": 0.56}],
     "lines": ["Jaj, sáros lett a cipőnk a mezőn!"], "prompt": "st9_toroljuk_cipot", "who": "labtorlo", "times": 3},
    ask("Mit töröltünk meg?", "Megtöröltük a cipőnket.", cast=[{"id": "emma", "x": 0.3}, {"id": "cica", "x": 0.7}]),
    {"t": "say", "place": "garden", "props": [], "cast": [{"id": "emma", "x": 0.2, "act": "happy"}, {"id": "napozoagy", "x": 0.5, "sz": 0.5}, {"id": "cica", "x": 0.82, "act": "sleep"}],
     "lines": ["st9_pihenunk"]},
    rep("st9_pihenunk"),
    {"t": "reward", "lines": ["st9_kaptal_napraforgo"]},
]},

# 9 ------------------------------------------------------------------ A víz partján (game: swim ring and biscuits, drag + count)
# Goal: a day at the beach - Emma wants to swim (safely), papa rows, and they send mama a postcard.
{"id": "ch9_viz", "beats": [
    {"t": "say", "place": "beach", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "papa", "x": 0.7}], "lines": ["st9_strandra"]},
    rep("st9_strandra"),
    {"t": "say", "cast": show("emma", "papa", "to", "part"),
     "lines": [E("Mennyi víz! Mi minden van itt, papa?"), P("Ez a tó, az pedig a part.")]},
    spell("strand", "Papa egy táblát lát a parton.", "Rakd ki, mi van ráírva: strand!"),
    {"t": "say", "place": "beach", "props": [], "cast": EP, "lines": [E("Úszni szeretnék!"), {"k": "st9_viz_biztonsag", "who": "papa"}]},
    {"t": "drag", "place": "beach", "props": [], "cast": [{"id": "emma", "x": 0.75}], "lines": [], "prompt": "st9_mi_kell_uszashoz",
     "items": ["hinar", "uszogumi", "ko"], "answer": "uszogumi", "to": "emma", "reply": ["st9_uszunk"]},
    rep("st9_uszunk"),
    ask("Mit vett fel Emma?", "Úszógumit vett fel."),
    {"t": "say", "place": "beach", "props": [], "cast": [{"id": "emma", "x": 0.25}, {"id": "papa", "x": 0.7, "act": "sail"}],
     "lines": [P("Most én jövök! Beülök a csónakba.")]},
    ask("Mit csinál papa?", "st9_csonakazunk"),
    {"t": "count", "place": "beach", "props": [], "cast": [{"id": "emma", "x": 0.25}, {"id": "papa", "x": 0.75}],
     "lines": [P("Megéheztem az evezésben! Három kekszet kérek.")], "prompt": "Adj papának három kekszet!", "item": "keksz", "to": "papa", "n": 3,
     "then": {"cast": {"papa": {"act": "eat"}}}, "reply": [P("Köszönöm, Emma!")]},
    ask("Hány kekszet kért papa?", "Három kekszet kért."),
    trace("viz", E("Írjunk képeslapot mamának!"), "Emma vizet rajzol rá. Írd alá: víz!"),
    spell("mama", "A képeslap mamának megy. Rakd ki: mama!"),
    rep("Szép nap volt a strandon!"),
    {"t": "reward", "lines": ["st9_kaptal_szemuveg"]},
]},

# 10 ----------------------------------------------------------------- Hegyek és völgyek (game: broken trail sign, puzzle)
# Goal: climb to the top of the mountain - mend the trail sign, find the peak, rest, and sign the summit book.
{"id": "ch9_hegy", "beats": [
    {"t": "say", "place": "mountain", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "papa", "x": 0.7}],
     "lines": [{"k": "st9_hegyre_maszunk", "who": "papa"}]},
    rep("st9_hegyre_maszunk"),
    {"t": "say", "cast": [{"id": "emma", "x": 0.3, "act": "sad"}, {"id": "papa", "x": 0.7}],
     "lines": [P("Jaj! Az útjelző tábla leesett és összetört."), E("Rakjuk össze, hogy lássuk az utat!")]},
    {"t": "puzzle", "pic": "pz_ch9_hegy", "name": "hegy"},
    spell("hegy", "Kész a tábla! Írjuk vissza rá a szót.", "Rakd ki: hegy!"),
    {"t": "say", "cast": EP, "lines": [P("Most már látjuk az utat."), P("Lent van a völgy, fent a csúcs.")]},
    {"t": "find", "place": "mountain", "props": [], "cast": pics("volgy", "taj", "csucs", "hegy"),
     "lines": ["Papa a hegy legtetejére szeretne felmenni."], "prompt": "q_csucs", "answer": "csucs", "among": ["volgy", "taj", "hegy"], "reply": ["Igen! Az a csúcs."]},
    {"t": "drag", "place": "mountain", "props": [], "cast": [{"id": "papa", "x": 0.25}, {"id": "emma", "x": 0.72, "act": "sad"}],
     "lines": [E("Elfáradtam, papa!"), P("Pihenjünk! Egyél egy almát, hogy legyen erőd.")], "prompt": "Adj Emmának almát!",
     "items": ["alma", "ko", "kulcs"], "answer": "alma", "to": "emma", "then": {"cast": {"emma": {"act": "eat"}}}, "reply": [E("Köszönöm! Már megyek is tovább.")]},
    ask("Mit evett Emma?", "Emma almát evett."),
    {"t": "say", "place": "mountain", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "papa", "x": 0.7, "act": "happy"}],
     "lines": ["st9_fent_a_csucson"]},
    ask("Hol vagyunk?", "st9_fent_a_csucson"),
    rep("Juhé! Felértünk!"),
    trace("emma", P("Itt a csúcskönyv. Írjuk be a nevünket!"), "Írd be: Emma!"),
    spell("papa", "Papa neve is bekerül a csúcskönyvbe.", "Rakd ki: papa!"),
    {"t": "say", "place": "mountain", "props": [], "cast": [{"id": "emma", "x": 0.2, "act": "happy"}, {"id": "papa", "x": 0.48}, {"id": "var", "x": 0.82, "sz": 0.5}],
     "lines": ["st9_messze", E("Ott egy vár! Biztos hercegnő lakik benne.")]},
    ask("Mit látunk messze?", "Egy várat látunk."),
    rep("Szia, hercegnő!"),
    {"t": "reward", "lines": ["st9_kaptal_hatizsak"]},
]},

# 11 ----------------------------------------------------------------- Az égen (game: what stays outside, sort)
# Goal: Emma draws the sky by day and by night; the cat wants to take the Moon home and learns it lives outside.
{"id": "ch9_eg", "beats": [
    {"t": "say", "place": "garden", "night": False, "props": [], "cast": show("emma", "cica", "nap", "felho"),
     "lines": ["st9_nezd_az_eget", C("Mi van ott fent?"), E("A nap és egy felhő.")]},
    rep("Süt a nap az égen.", cast=[{"id": "emma", "x": 0.35}, {"id": "cica", "x": 0.7}]),
    {"t": "say", "cast": [{"id": "emma", "x": 0.35}, {"id": "cica", "x": 0.7, "act": "sad"}],
     "lines": [C("Jaj! Eltűnt a nap!"), E("Csak egy felhő takarja el.")]},
    ask("Hol van a nap?", "A felhő mögött van."),
    trace("felho", E("Lerajzolom az eget, és odaírom, mi van rajta."), "Írd a rajzra: felhő!"),
    {"t": "say", "place": "space", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "cica", "x": 0.7, "act": "happy"}],
     "lines": ["st9_este_az_egen"]},
    {"t": "find", "place": "space", "props": [], "cast": pics("csillag", "bolygo", "hold", "nap"),
     "lines": ["A cica a szép kerek Holdat keresi."], "prompt": "q_hold", "answer": "hold", "among": ["csillag", "bolygo", "nap"], "reply": ["st9_a_hold_vilagit"]},
    ask("Mi világít az égen?", "st9_a_hold_vilagit", cast=[{"id": "emma", "x": 0.3}, {"id": "cica", "x": 0.7}]),
    rep("De szép a Hold!"),
    spell("hold", E("A Holdat is lerajzolom."), "Rakd ki a rajzra: hold!"),
    {"t": "say", "lines": [C("Vigyük be a Holdat a szobába!"), E("Nem lehet! A Hold kint lakik, az égen."), "Mi van kint, és mi van otthon? Válogasd szét!"]},
    {"t": "sort", "bins": [{"world": "kint", "icon": "fa", "items": ["nap", "felho", "hold"]}, {"world": "otthon", "icon": "agy", "items": ["kulcs", "agy", "ajto"]}]},
    ask("Hol lakik a Hold?", "Fent az égen."),
    {"t": "say", "place": "space", "props": [], "cast": [{"id": "cica", "x": 0.5, "act": "happy", "dy": -0.2}], "lines": ["A cica elaludt.", "st9_cica_repul"]},
    rep("Jó éjszakát, Hold!"),
    {"t": "reward", "lines": ["st9_kaptal_palast"]},
]},

# 12 ----------------------------------------------------------------- Emlékszel? (game: supper apples for the cat, count)
# Goal: Emma and the cat camp in the garden tonight, but the cat fears the dark: tent, supper, a false scare (the ground squirrel), and the Moon lights up.
{"id": "ch9_emlekszel", "beats": [
    {"t": "say", "place": "garden", "night": False, "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "cica", "x": 0.72, "act": "sad"}],
     "lines": [E("Ma este a kertben alszunk, sátorban!"), C("De én félek a sötétben!"), E("Ne félj, cica! Veled leszek.")]},
    ask("Hol alszunk ma este?", "A sátorban alszunk."),
    {"t": "tap", "place": "garden", "cast": [{"id": "emma", "x": 0.25}], "props": [{"id": "sator", "x": 0.62, "y": 0.6, "s": 0.38}],
     "lines": [E("Először sátor kell.")], "prompt": "st9_allitsuk_fel", "target": "sator", "reply": ["st9_all_a_sator"]},
    rep("st9_all_a_sator"),
    spell("sator", E("Írjunk táblát a sátor elé!"), "Rakd ki: sátor!"),
    {"t": "say", "place": "garden", "props": [], "cast": [{"id": "emma", "x": 0.3}, {"id": "cica", "x": 0.72, "act": "sad"}],
     "lines": [C("Éhes vagyok. Vacsora nélkül nem tudok aludni!"), E("Szedjünk almát! De melyik fáról?")]},
    {"t": "find", "place": "garden", "props": [], "cast": pics("fenyofa", "almafa", "fuzfa"),
     "prompt": "q_almafa", "answer": "almafa", "among": ["fenyofa", "fuzfa"], "reply": ["st9_alma_a_fan"]},
    {"t": "count", "place": "garden", "props": [], "cast": [{"id": "emma", "x": 0.25}, {"id": "cica", "x": 0.75}],
     "lines": [C("Éhes vagyok! Két almát kérek.")], "prompt": "Adj a cicának két almát!", "item": "alma", "to": "cica", "n": 2,
     "then": {"cast": {"cica": {"act": "eat"}}}, "reply": [C("Köszönöm, Emma!")]},
    ask("Hány almát kért a cica?", "Két almát kért."),
    {"t": "say", "place": "garden", "night": True, "props": [], "cast": [{"id": "emma", "x": 0.3}, {"id": "cica", "x": 0.72, "act": "scared"}],
     "lines": ["Este lett. Sötét van a kertben.", C("Jaj! Valami mozog a bokorban!"), "st9_emlekszel"]},
    {"t": "seek", "place": "garden", "cast": [], "props": [], "lines": ["Ki lehet az? Keresd meg!"],
     "spots": [{"pic": "ko", "x": 0.2, "y": 0.78, "s": 0.24}, {"pic": "virag", "x": 0.52, "y": 0.72, "s": 0.24},
               {"pic": "bokor", "x": 0.82, "y": 0.66, "s": 0.3, "hide": "urge", "line": "st9_urge_bokorban"}], "order": ["urge"]},
    ask("Ki mozgott a bokorban?", "Csak egy ürge volt.", cast=[{"id": "emma", "x": 0.3}, {"id": "cica", "x": 0.72}]),
    {"t": "say", "cast": [{"id": "emma", "x": 0.3}, {"id": "cica", "x": 0.72, "act": "sad"}],
     "lines": [E("Az ürge nem bánt. Ő is aludni megy."), C("De még mindig sötét van!"), "Emma felnéz az égre."]},
    {"t": "find", "place": "space", "props": [], "cast": pics("nap", "hold", "felho"),
     "prompt": "st9_mi_vilagit_ejjel", "answer": "hold", "among": ["nap", "felho"], "reply": ["st9_a_hold_vilagit"]},
    rep("st9_a_hold_vilagit", place="garden", cast=[{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "cica", "x": 0.72, "act": "happy"}]),
    spell("hold", E("Rárajzolom a Holdat a táblára is, hogy mindig világítson."), "Rakd ki a rajzra: hold!"),
    {"t": "pet", "place": "garden", "props": [], "cast": [{"id": "emma", "x": 0.3}, {"id": "cica", "x": 0.72}],
     "lines": [C("Világít a Hold. Már nem félek!")], "prompt": "st_simogasd", "who": "cica", "times": 3, "then": {"cast": {"cica": {"act": "sleep"}}}},
    ask("Fél még a cica?", "Már nem fél."),
    rep("Jó éjszakát, Hold!"),
    {"t": "reward", "lines": ["st9_kaptal_tiara"]},
]},
]
