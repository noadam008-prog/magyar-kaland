# Chapter 2 – "A királyi konyha", rewritten as connected stories (rules: see README.md).
# New letters: L (labda, lesson 4) and K (keksz, lesson 2).

E = lambda t: {"k": t, "who": "emma"}
P = lambda t: {"k": t, "who": "papa"}
M = lambda t: {"k": t, "who": "mama"}
C = lambda t: {"k": t, "who": "cica"}
K = lambda t: {"k": t, "who": "kutya"}


def rep(text, **kw):
    return {"t": "repeat", "lines": ["mondd", text], "clip": text, **kw}


def ask(q, a, **kw):
    return {"t": "ask", "lines": [q], "clip": a, **kw}


BASKET = {"id": "basket", "e": "🧺", "x": 0.6, "y": 0.62, "s": 0.3}

LESSONS = [
# 1 ------------------------------------------------------------------ A cica a piacon
# Mama asks for apples; Emma writes a list, shops, the cat steals the apple, they bring it home.
{"id": "gyumolcs", "beats": [
    {"t": "say", "place": "hall", "cast": [{"id": "mama", "x": 0.22}, {"id": "emma", "x": 0.55}, {"id": "cica", "x": 0.82}], "props": [],
     "lines": [M("Emma, elfogyott az alma. Hozol a piacról?"), E("Hozok! Írjunk listát!")]},
    {"t": "step", "lines": ["Mama almát kér. Írd a listára: alma!"], "step": {"t": "trace", "word": "alma"}},
    {"t": "step", "lines": [E("Én epret is kérek!"), "Ezt is írjuk fel. Rakd ki: eper!"], "step": {"t": "spell", "words": ["eper"], "n": 1}},
    {"t": "tap", "place": "gate", "cast": [{"id": "emma", "x": 0.22}, {"id": "cica", "x": 0.8}], "props": [{"id": "gate", "x": 0.5, "y": 0.36, "s": 0.5}],
     "lines": ["st_piacra"], "prompt": "st_nyisd_kaput", "target": "gate"},
    rep("st_piacra"),
    {"t": "meet", "place": "market", "props": [], "cast": [{"id": "alma", "x": 0.14, "sz": 0.62}, {"id": "banan", "x": 0.38, "sz": 0.62}, {"id": "korte", "x": 0.62, "sz": 0.62}, {"id": "eper", "x": 0.86, "sz": 0.62}],
     "lines": ["Mennyi gyümölcs! Mi ez?"], "prompt": "st_erintsd_meg", "who": ["alma", "banan", "korte", "eper"],
     "say": {"alma": "lnev_alma", "banan": "lnev_banan", "korte": "lnev_korte", "eper": "lnev_eper"}, "act": "happy"},
    ask("Mit kér mama?", "Mama almát kér.", place="market", cast=[{"id": "emma", "x": 0.18, "sz": 0.62}], props=[{"id": "alma", "x": 0.6, "y": 0.4, "s": 0.42}]),
    rep("lnev_alma"),
    {"t": "home", "place": "market", "cast": [{"id": "emma", "x": 0.15, "sz": 0.8}], "props": [BASKET],
     "lines": ["Megvesszük mindet!", "st_tedd_kosarba"], "items": ["alma", "eper", "banan", "korte"], "ask": True, "target": "basket"},
    {"t": "say", "place": "market", "cast": [{"id": "emma", "x": 0.3, "act": "sad"}, {"id": "cica", "x": 0.78, "act": "run"}], "props": [],
     "lines": ["st_hoppa_cica", E("Cica, hol vagy? Mamának kell az alma!")]},
    {"t": "seek", "place": "market", "cast": [], "props": [], "lines": ["st_keressuk"],
     "spots": [{"e": "⛱️", "x": 0.2, "y": 0.66, "s": 0.28}, {"e": "🧺", "x": 0.8, "y": 0.7, "s": 0.26, "hide": "cica"}, {"e": "📦", "x": 0.5, "y": 0.76, "s": 0.26, "hide": "kutya"}],
     "order": ["cica"], "say": {"cica": "st_miau", "kutya": "lnev_kutya"}},
    ask("Ki vitte el az almát?", "A cica vitte el.", place="market", cast=[{"id": "emma", "x": 0.3}, {"id": "cica", "x": 0.72}], props=[]),
    {"t": "pet", "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "cica", "x": 0.72}], "lines": ["st_megvan_rossz", C("Miau! Tessék, itt az alma.")],
     "prompt": "st_simogasd", "who": "cica", "times": 2, "then": {"cast": {"cica": {"act": "happy"}}}},
    {"t": "say", "place": "hall", "cast": [{"id": "mama", "x": 0.22}, {"id": "emma", "x": 0.55, "act": "happy"}, {"id": "cica", "x": 0.82}],
     "props": [{"id": "alma", "x": 0.4, "y": 0.5, "s": 0.14}], "lines": [E("Mama, itt az alma!"), M("Köszönöm, Emma! De szép piros!")]},
    ask(M("Mit hoztál a piacról?"), "Almát hoztam."),
    rep("Mama, itt az alma!"),
    {"t": "reward", "lines": ["st_kaptal_kalap"]},
]},

# 2 ------------------------------------------------------------------ Hány alma?
# Emma takes the orders for the table, writes them down, counts the food onto the plates.
{"id": "szamol", "beats": [
    {"t": "tap", "place": "dining", "cast": [{"id": "papa", "x": 0.18}, {"id": "mama", "x": 0.5}, {"id": "cica", "x": 0.82}], "props": [{"id": "table", "e": "🍽️", "x": 0.5, "y": 0.3, "s": 0.22}],
     "lines": ["st_teritsunk"], "prompt": "st_erintsd_asztalt", "target": "table"},
    {"t": "say", "cast": [{"id": "papa", "x": 0.3}, {"id": "emma", "x": 0.72}], "props": [],
     "lines": [E("Ki mit kér? Felírom a listára!"), P("Én két almát kérek!")]},
    ask("Hány almát kér papa?", "Két almát kér."),
    {"t": "step", "lines": ["Írjuk fel, mit kér papa. Rakd ki: alma!"], "step": {"t": "spell", "words": ["alma"], "n": 1}},
    {"t": "count", "place": "dining", "cast": [{"id": "papa", "x": 0.75}], "props": [], "lines": ["st_papa_ket_alma"], "prompt": "st_tedd_tanyerra",
     "item": "alma", "to": "papa", "n": 2, "then": {"cast": {"papa": {"act": "happy"}}}},
    rep("Egy alma, két alma."),
    {"t": "say", "cast": [{"id": "mama", "x": 0.3}, {"id": "emma", "x": 0.72}], "lines": [E("És te, mama? Mit kérsz?"), M("Én három kekszet kérek!")]},
    {"t": "step", "lines": ["Keksz. Milyen betűvel kezdődik?"], "step": {"t": "letter", "l": "k", "word": "keksz"}},
    {"t": "step", "lines": ["Ezt is írd fel a listára: keksz!"], "step": {"t": "trace", "word": "keksz"}},
    ask("Hány kekszet kér mama?", "Három kekszet kér."),
    {"t": "count", "cast": [{"id": "mama", "x": 0.75}], "lines": ["st_mama_harom_keksz"], "prompt": "st_tedd_tanyerra",
     "item": "keksz", "to": "mama", "n": 3, "then": {"cast": {"mama": {"act": "happy"}}}},
    rep("st_mama_harom_keksz"),
    {"t": "count", "cast": [{"id": "cica", "x": 0.75}], "lines": [C("Miau! Én is kérek! Egy tojást!"), "st_cica_egy_tojas"], "prompt": "st_tedd_tanyerra",
     "item": "tojas", "to": "cica", "n": 1, "then": {"cast": {"cica": {"act": "happy"}}}},
    ask("Mit kér a cica?", "Egy tojást kér."),
    {"t": "find", "place": "dining", "cast": [{"id": "papa", "x": 0.8}],
     "props": [{"id": "a1", "pic": "alma", "n": 1, "x": 0.2, "y": 0.24, "s": 0.24, "say": "lszam_1_alma"}, {"id": "a2", "pic": "alma", "n": 2, "x": 0.5, "y": 0.24, "s": 0.24}, {"id": "a3", "pic": "alma", "n": 3, "x": 0.3, "y": 0.52, "s": 0.24, "say": "lszam_3_alma"}],
     "lines": [P("Hol az én tányérom?")], "prompt": "ltghany_papa_alma", "answer": "a2", "then": {"props": []}, "reply": ["ltgn_papa_2_alma"]},
    {"t": "meet", "place": "dining", "props": [], "cast": [{"id": "papa", "x": 0.18, "plate": 2, "plateItem": "alma"}, {"id": "mama", "x": 0.5, "plate": 3, "plateItem": "keksz"}, {"id": "cica", "x": 0.82, "plate": 1, "plateItem": "tojas"}],
     "lines": ["Kész az asztal! Mindenki ehet."], "prompt": "st_erintsd_meg", "who": ["papa", "mama", "cica"],
     "say": {"papa": "ltgn_papa_2_alma", "mama": "ltgn_mama_3_keksz", "cica": "ltg_cica_tojas"}, "act": "eat"},
    rep("st_jo_etvagyat"),
    {"t": "reward", "lines": ["st_kaptal_masni"]},
]},

# 3 ------------------------------------------------------------------ Királyi reggeli
# Emma serves breakfast: she writes the menu, asks everybody what they want, then orders herself.
{"id": "eszik", "beats": [
    {"t": "say", "place": "kitchen", "cast": [{"id": "emma", "x": 0.5}], "props": [], "lines": ["st_itt_reggeli", E("Ma én adom a reggelit! Mi van itthon?")]},
    {"t": "meet", "place": "kitchen", "cast": [{"id": "kenyer", "x": 0.14, "sz": 0.62}, {"id": "tej", "x": 0.38, "sz": 0.62}, {"id": "sajt", "x": 0.62, "sz": 0.62}, {"id": "tojas", "x": 0.86, "sz": 0.62}],
     "prompt": "st_erintsd_meg", "who": ["kenyer", "tej", "sajt", "tojas"],
     "say": {"kenyer": "lnev_kenyer", "tej": "lnev_tej", "sajt": "lnev_sajt", "tojas": "lnev_tojas"}, "act": "happy"},
    rep("lnev_kenyer", place="kitchen", cast=[{"id": "emma", "x": 0.18, "sz": 0.62, "act": "happy"}], props=[{"id": "kenyer", "x": 0.6, "y": 0.4, "s": 0.42}]),
    {"t": "step", "lines": ["Írjuk fel a táblára, mi a reggeli. Rakd ki: kenyér!"], "step": {"t": "spell", "words": ["kenyer"], "n": 1}},
    {"t": "drag", "place": "hall", "cast": [{"id": "papa", "x": 0.75}], "props": [], "lines": ["Emma megkérdezi: Papa, mit kérsz?", {"k": "st_kenyeret_kerek", "who": "papa"}], "prompt": "st_vidd_oda",
     "items": ["kenyer", "tej", "sajt"], "answer": "kenyer", "to": "papa", "then": {"cast": {"papa": {"act": "eat", "plate": 1, "plateItem": "kenyer"}}}, "reply": ["ltg_papa_kenyer"]},
    ask("ltgmit_papa_eszik", "ltg_papa_kenyer"),
    {"t": "drag", "cast": [{"id": "mama", "x": 0.75}], "lines": ["Mama, mit kérsz?", {"k": "st_tojast_kerek", "who": "mama"}], "prompt": "st_vidd_oda",
     "items": ["sajt", "tojas", "kenyer"], "answer": "tojas", "to": "mama", "then": {"cast": {"mama": {"act": "eat", "plate": 1, "plateItem": "tojas"}}}, "reply": ["ltg_mama_tojas"]},
    rep("ltg_mama_tojas"),
    {"t": "drag", "cast": [{"id": "cica", "x": 0.75}], "lines": ["Cica, mit kérsz?", {"k": "st_tejet_kerek", "who": "cica"}], "prompt": "st_vidd_oda",
     "items": ["tojas", "kenyer", "tej"], "answer": "tej", "to": "cica", "then": {"cast": {"cica": {"act": "drink", "plate": 1, "plateItem": "tej"}}}, "reply": ["ltg_cica_tej"]},
    ask("ltgmit_cica_iszik", "ltg_cica_tej"),
    {"t": "step", "lines": ["A cica megitta az összes tejet!", "Vennünk kell. Írd a listára: tej!"], "step": {"t": "trace", "word": "tej"}},
    {"t": "say", "cast": [{"id": "papa", "x": 0.25, "act": "eat", "plate": 1, "plateItem": "kenyer"}, {"id": "emma", "x": 0.7}], "lines": [P("Te még nem ettél, Emma!")]},
    ask(P("Mit kérsz?"), "st_tojast_kerek"),
    {"t": "drag", "cast": [{"id": "emma", "x": 0.75}], "lines": [E("Tojást kérek!")], "prompt": "st_vidd_oda",
     "items": ["tej", "tojas", "sajt"], "answer": "tojas", "to": "emma", "then": {"cast": {"emma": {"act": "eat", "plate": 1, "plateItem": "tojas"}}}, "reply": [E("Köszönöm! De finom!")]},
    rep("st_tojast_kerek"),
    {"t": "find", "place": "hall", "props": [], "cast": [{"id": "papa", "x": 0.2, "act": "eat", "plate": 1, "plateItem": "kenyer"}, {"id": "mama", "x": 0.5, "act": "eat", "plate": 1, "plateItem": "tojas"}, {"id": "cica", "x": 0.8, "act": "drink", "plate": 1, "plateItem": "tej"}],
     "lines": ["Mindenki reggelizik."], "prompt": "ltgki_kenyer", "answer": "papa", "among": ["mama", "cica"], "reply": ["ltg_papa_kenyer"]},
    rep("Köszönöm a reggelit!"),
    {"t": "reward", "lines": ["st_kaptal_kesztyu"]},
]},

# 4 ------------------------------------------------------------------ Piknik a kertben
# The wind blows the picnic away; they find the food, sort it from the dog's toys, feed the dog.
{"id": "uzsonna", "beats": [
    {"t": "tap", "place": "garden", "cast": [{"id": "emma", "x": 0.22}, {"id": "cica", "x": 0.8}], "props": [{"id": "blanket", "e": "🧺", "x": 0.5, "y": 0.5, "s": 0.22}],
     "lines": ["st_piknik"], "prompt": "st_nyisd_kosarat", "target": "blanket"},
    rep("st_piknik"),
    {"t": "step", "lines": ["Kenyér, sajt és keksz van a kosárban.", "Írjuk rá a kosárra! Rakd ki: keksz!"], "step": {"t": "spell", "words": ["keksz"], "n": 1}},
    {"t": "say", "place": "garden", "cast": [{"id": "emma", "x": 0.22, "act": "sad"}, {"id": "cica", "x": 0.8, "act": "run"}], "props": [{"id": "wind", "e": "🌬️", "x": 0.5, "y": 0.3, "s": 0.24}],
     "lines": ["st_fuj_szel", E("Jaj! Elrepült az uzsonna!")]},
    {"t": "seek", "place": "garden", "cast": [], "props": [], "lines": ["st_keresd_etelt"],
     "spots": [{"e": "🌳", "x": 0.18, "y": 0.64, "s": 0.3, "hide": "kenyer"}, {"e": "🌷", "x": 0.5, "y": 0.7, "s": 0.26, "hide": "sajt"}, {"e": "🍂", "x": 0.32, "y": 0.88, "s": 0.24, "hide": "keksz"}, {"e": "🌻", "x": 0.8, "y": 0.66, "s": 0.26}],
     "order": ["kenyer", "sajt", "keksz"]},
    ask("Hol volt a kenyér?", "A fa alatt volt.", place="garden", cast=[{"id": "emma", "x": 0.22}, {"id": "cica", "x": 0.8}], props=[]),
    {"t": "say", "cast": [{"id": "emma", "x": 0.22}, {"id": "kutya", "x": 0.75, "act": "run"}], "lines": [K("Vau! A szél az én játékaimat is elfújta!")]},
    {"t": "sort", "lines": ["Minden összekeveredett! Mi étel és mi játék?"],
     "bins": [{"world": "etel", "icon": "kenyer", "items": ["kenyer", "sajt", "keksz"]}, {"world": "jatek", "icon": "labda", "items": ["maci", "vodor", "epitokocka"]}]},
    {"t": "home", "place": "garden", "cast": [{"id": "cica", "x": 0.85, "sz": 0.7}], "props": [{"id": "basket", "e": "🧺", "x": 0.45, "y": 0.62, "s": 0.3}],
     "lines": ["Az étel visszamegy a kosárba.", "st_tedd_kosarba"], "items": ["kenyer", "sajt", "keksz"], "ask": True, "target": "basket"},
    {"t": "drag", "place": "garden", "cast": [{"id": "emma", "x": 0.22}, {"id": "kutya", "x": 0.75, "act": "happy"}], "props": [], "lines": [{"k": "st_en_is_kerek", "who": "kutya"}],
     "prompt": "ltgmit_kutya_eszik", "items": ["keksz", "tej", "alma"], "answer": "keksz", "to": "kutya", "then": {"cast": {"kutya": {"act": "eat"}}}, "reply": ["ltg_kutya_keksz"]},
    rep("ltg_kutya_keksz"),
    ask("Ki kért kekszet?", "A kutya kért kekszet."),
    {"t": "say", "cast": [{"id": "emma", "x": 0.22}, {"id": "kutya", "x": 0.75, "act": "happy"}], "props": [{"id": "labda", "x": 0.5, "y": 0.5, "s": 0.16}],
     "lines": [K("Vau! Köszönöm! Hoztam egy labdát. Játsszunk!")]},
    {"t": "step", "lines": ["Labda. Milyen betűvel kezdődik?"], "step": {"t": "letter", "l": "l", "word": "labda"}},
    {"t": "step", "lines": ["Kié a labda? Írjuk rá a nevét. Rakd ki: kutya!"], "step": {"t": "spell", "words": ["kutya"], "n": 1}},
    ask("Kié a labda?", "A kutyáé a labda."),
    rep("Játsszunk a labdával!"),
    {"t": "reward", "lines": ["st_kaptal_virag_ruha"]},
]},

# 5 ------------------------------------------------------------------ Ki mit szeret?
# The cat does not like its apple. Emma finds out who likes what and writes it on the snack board.
{"id": "szereti", "beats": [
    {"t": "say", "place": "throne", "cast": [{"id": "emma", "x": 0.25}, {"id": "cica", "x": 0.75}], "props": [], "lines": ["st_uzsonna_kastely"]},
    {"t": "say", "cast": [{"id": "emma", "x": 0.25}, {"id": "cica", "x": 0.75, "act": "sad"}], "props": [{"id": "alma", "x": 0.5, "y": 0.5, "s": 0.14}],
     "lines": ["lado_1_alma_cica", C("Miau! Nem kérem!")]},
    ask("Szereti a cica az almát?", "Nem, nem szereti."),
    {"t": "drag", "props": [], "cast": [{"id": "cica", "x": 0.75}], "lines": ["lnsz_cica_alma"], "prompt": "st_mit_szeret_cica", "items": ["banan", "tej", "alma"], "answer": "tej", "to": "cica",
     "wrongSay": {"banan": "lnsz_cica_banan", "alma": "lnsz_cica_alma"}, "then": {"cast": {"cica": {"act": "drink"}}}, "reply": ["lsz_cica_tej"]},
    rep("lsz_cica_tej"),
    {"t": "step", "cast": [{"id": "emma", "x": 0.25}, {"id": "cica", "x": 0.75, "act": "drink"}], "lines": [E("Felírom a táblára, ki mit szeret!"), "A cica a tejet szereti. Írd fel: tej!"], "step": {"t": "trace", "word": "tej"}},
    {"t": "drag", "cast": [{"id": "papa", "x": 0.75}], "lines": [P("Én is éhes vagyok!"), "lnsz_papa_tej"], "prompt": "st_mit_szeret_papa", "items": ["tej", "sajt", "alma"], "answer": "sajt", "to": "papa",
     "wrongSay": {"tej": "lnsz_papa_tej", "alma": "lnsz_papa_alma"}, "then": {"cast": {"papa": {"act": "eat"}}}, "reply": ["lsz_papa_sajt"]},
    ask("st_mit_szeret_papa", "lsz_papa_sajt"),
    {"t": "drag", "cast": [{"id": "mama", "x": 0.75}], "lines": [M("És nekem mit hoztál, Emma?")], "prompt": "st_mit_szeret_mama", "items": ["sajt", "alma", "tej"], "answer": "alma", "to": "mama",
     "wrongSay": {"sajt": "lnsz_mama_sajt", "tej": "lnsz_mama_tej"}, "then": {"cast": {"mama": {"act": "eat"}}}, "reply": ["lsz_mama_alma"]},
    rep("lsz_mama_alma"),
    {"t": "step", "lines": ["Ezt is írjuk a táblára. Rakd ki: alma!"], "step": {"t": "spell", "words": ["alma"], "n": 1}},
    {"t": "find", "props": [], "cast": [{"id": "papa", "x": 0.2, "act": "eat"}, {"id": "mama", "x": 0.5, "act": "eat"}, {"id": "cica", "x": 0.8, "act": "drink"}],
     "lines": ["Kész a tábla! Emlékszel?"], "prompt": "Ki szereti a sajtot?", "answer": "papa", "among": ["mama", "cica"], "reply": ["lsz_papa_sajt"]},
    {"t": "say", "cast": [{"id": "emma", "x": 0.3}, {"id": "cica", "x": 0.7}], "lines": [C("Miau! És te, Emma?")]},
    ask(C("Te kit szeretsz?"), "st_szeretem_cicat"),
    {"t": "pet", "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "cica", "x": 0.7}], "lines": [{"k": "st_szeretem_cicat", "who": "emma"}], "prompt": "st_olelj_cicat",
     "who": "cica", "times": 1, "then": {"cast": {"cica": {"act": "happy"}, "emma": {"act": "happy"}}}},
    rep("st_szeretem_cicat"),
    {"t": "reward", "lines": ["st_kaptal_gyuru"]},
]},
]
