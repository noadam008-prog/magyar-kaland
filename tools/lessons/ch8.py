# Chapter 8 – "Az óriás és a törpe", rewritten as connected stories (rules: see README.md).
# New letters: N (lesson 1, nagy), GY (lesson 3, gyümölcs), R (lesson 5, ruha).

E = lambda t: {"k": t, "who": "emma"}
M = lambda t: {"k": t, "who": "mama"}
C = lambda t: {"k": t, "who": "cica"}
T = lambda t: {"k": t, "who": "torpe"}

EMMA_TORPE = [{"id": "emma", "x": 0.3}, {"id": "torpe", "x": 0.72, "sz": 0.5}]
EMMA_TORPE_HAPPY = [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "torpe", "x": 0.72, "sz": 0.5, "act": "happy"}]


def rep(text, **kw):
    return {"t": "repeat", "lines": ["mondd", text], "clip": text, **kw}


def ask(q, a, **kw):
    return {"t": "ask", "lines": [q], "clip": a, **kw}


def cards(*ids):
    """Word cards in a row, laid out like the original lessons do."""
    n = len(ids)
    return [{"id": i, "x": (k + 0.5) / n, "sz": 0.58} for k, i in enumerate(ids)]


LESSONS = [
# 1 ------------------------------------------------------------------ Emma varázspálcája
{"id": "ch8_palca", "beats": [
    {"t": "say", "place": "throne", "props": [], "cast": [{"id": "emma", "x": 0.35, "act": "happy"}, {"id": "cica", "x": 0.72}], "lines": ["st8_varazspalca"]},
    {"t": "tap", "cast": [{"id": "emma", "x": 0.25}], "props": [{"id": "al1", "pic": "alma", "x": 0.65, "y": 0.6, "s": 0.16}],
     "lines": ["st8_varazsolj"], "prompt": "st8_erintsd_almat", "target": "al1",
     "then": {"props": [{"id": "al1", "pic": "alma", "x": 0.62, "y": 0.52, "s": 0.42}]}, "reply": ["st8_nagy_alma"]},
    ask("Milyen lett az alma?", "Az alma nagy."),
    {"t": "step", "lines": [E("Felírom a varázsszót: nagy!")], "step": {"t": "letter", "l": "n", "word": "nagy"}},
    rep("w_nagy"),
    {"t": "say", "place": "garden", "props": [], "cast": EMMA_TORPE,
     "lines": ["st8_itt_a_torpe", T("st8_torpe_szia"), T("Jaj, elvesztettem a kalapomat!")]},
    {"t": "find", "cast": [], "props": [{"id": "big", "pic": "kalap", "x": 0.3, "y": 0.55, "s": 0.38}, {"id": "small", "pic": "kalap", "x": 0.72, "y": 0.62, "s": 0.14}],
     "lines": ["Emma két kalapot talál a fűben."], "prompt": "st8_melyik_a_torpe_kalapja", "answer": "small", "reply": ["st8_pici_kalap"]},
    rep("st8_pici_kalap", props=[], cast=EMMA_TORPE_HAPPY),
    {"t": "step", "lines": [T("Köszönöm, Emma!"), "Hogy el ne vesszen, beleírjuk a kalapba: pici. Írd le!"], "step": {"t": "trace", "word": "pici"}},
    {"t": "find", "cast": [], "props": [{"id": "small", "pic": "cipo", "x": 0.3, "y": 0.62, "s": 0.14}, {"id": "big", "pic": "cipo", "x": 0.7, "y": 0.55, "s": 0.4}],
     "lines": ["Emma is keres valamit: a cipőjét. Az ő cipője nagy."], "prompt": "st8_add_a_nagy_cipot", "answer": "big", "reply": ["st8_a_cipo_nagy"]},
    ask("Milyen a cipő?", "A cipő nagy.", props=[], cast=EMMA_TORPE),
    {"t": "find", "cast": [], "props": [{"id": "big", "pic": "labda", "x": 0.68, "y": 0.55, "s": 0.4}, {"id": "small", "pic": "labda", "x": 0.28, "y": 0.62, "s": 0.16}],
     "lines": ["Emma két labdát varázsol. A törpe a kicsit kéri."], "prompt": "op_kicsi_q", "answer": "small", "reply": ["op_kicsi"]},
    {"t": "step", "props": [], "cast": EMMA_TORPE_HAPPY, "lines": ["A nagy labda Emmáé. Ráírjuk: nagy. Rakd ki!"], "step": {"t": "spell", "words": ["nagy"], "n": 1}},
    {"t": "say", "lines": [T("Játsszunk együtt!"), "st8_nagy_es_pici"]},
    rep("st8_nagy_es_pici"),
    ask("Ki a pici?", "A törpe pici."),
    {"t": "reward", "lines": ["st8_kaptal_nagy_masni"]},
]},

# 2 ------------------------------------------------------------------ Hosszú és rövid
{"id": "ch8_hosszu", "beats": [
    {"t": "say", "place": "station", "props": [], "cast": EMMA_TORPE, "lines": ["st8_vonatozunk", T("A játszószobába megyünk!")]},
    rep("st8_vonatozunk"),
    {"t": "step", "lines": ["Kell egy jegy! Emma ráírja: vonat. Írd le!"], "step": {"t": "trace", "word": "vonat"}},
    {"t": "find", "cast": [], "props": [{"id": "hosszu", "pic": "vonat", "x": 0.5, "y": 0.36, "s": 0.5, "n": 3}, {"id": "rovid", "pic": "vonat", "x": 0.5, "y": 0.62, "s": 0.22}],
     "lines": ["Két vonat áll itt. Emma és a törpe a hosszú vonatra száll."], "prompt": "op_hosszu_q", "answer": "hosszu", "reply": ["op_hosszu"]},
    ask("Milyen Emma vonata?", "A vonat hosszú.", props=[], cast=EMMA_TORPE),
    {"t": "find", "cast": [], "props": [{"id": "hosszu", "pic": "vonat", "x": 0.5, "y": 0.62, "s": 0.5, "n": 3}, {"id": "rovid", "pic": "vonat", "x": 0.5, "y": 0.36, "s": 0.22}],
     "lines": ["A cica lekéste a vonatot. Ő a rövid vonattal jön."], "prompt": "op_rovid_q", "answer": "rovid", "reply": ["op_rovid"]},
    rep("op_rovid", props=[], cast=[{"id": "cica", "x": 0.5, "act": "run"}]),
    {"t": "say", "place": "playroom", "props": [], "cast": [{"id": "emma", "x": 0.2, "act": "happy"}, {"id": "torpe", "x": 0.5, "sz": 0.5}, {"id": "cica", "x": 0.8}],
     "lines": ["Megérkeztek a játszószobába.", "st8_epitsunk_tornyot"]},
    {"t": "find", "cast": [], "props": [{"id": "magas", "pic": "kocka", "x": 0.3, "y": 0.45, "s": 0.4, "n": 4, "vert": True}, {"id": "alacsony", "pic": "kocka", "x": 0.72, "y": 0.62, "s": 0.3, "n": 2, "vert": True}],
     "lines": ["Emma magas tornyot épít."], "prompt": "op_magas_q", "answer": "magas", "reply": ["op_magas"]},
    {"t": "find", "cast": [], "props": [{"id": "magas", "pic": "kocka", "x": 0.7, "y": 0.45, "s": 0.4, "n": 4, "vert": True}, {"id": "alacsony", "pic": "kocka", "x": 0.28, "y": 0.62, "s": 0.3, "n": 2, "vert": True}],
     "lines": ["A törpe tornya alacsony."], "prompt": "op_alacsony_q", "answer": "alacsony", "reply": ["op_alacsony"]},
    ask("Milyen Emma tornya?", "Emma tornya magas.", props=[], cast=EMMA_TORPE),
    {"t": "say", "cast": [{"id": "cica", "x": 0.5, "act": "run"}], "lines": ["st8_cica_ledonti", "A cica megijedt, és elbújt."]},
    {"t": "seek", "place": "playroom", "cast": [], "props": [], "lines": ["Hol van a cica?"],
     "spots": [{"pic": "polc", "x": 0.2, "y": 0.6, "s": 0.28}, {"pic": "szekreny", "x": 0.55, "y": 0.62, "s": 0.32, "hide": "cica"},
               {"pic": "szonyeg", "x": 0.84, "y": 0.84, "s": 0.26}], "order": ["cica"], "say": {"cica": "st_miau"}},
    ask("Hol volt a cica?", "A szekrényben.", cast=[{"id": "emma", "x": 0.2}, {"id": "torpe", "x": 0.5, "sz": 0.5}, {"id": "cica", "x": 0.8, "act": "sad"}]),
    {"t": "say", "lines": [C("Bocsánat! Nem akartam."), T("Semmi baj! Holnap újra építünk.")]},
    rep("Holnap újra építünk!"),
    {"t": "step", "lines": ["Elrakják a kockákat. A dobozra ráírjuk: kocka. Rakd ki!"], "step": {"t": "spell", "words": ["kocka"], "n": 1}},
    {"t": "reward", "lines": ["st8_kaptal_lila_ruha"]},
]},

# 3 ------------------------------------------------------------------ Tele és üres
{"id": "ch8_tele", "beats": [
    {"t": "say", "place": "market", "props": [], "cast": [{"id": "emma", "x": 0.3}, {"id": "mama", "x": 0.72}],
     "lines": [M("st8_piacon_vagyunk"), M("Gyümölcsöt veszünk. Írjuk fel a listára!")]},
    {"t": "step", "lines": ["Emma felírja: gyümölcs."], "step": {"t": "letter", "l": "gy", "word": "gyumolcs"}},
    {"t": "find", "cast": [], "props": [{"id": "tele", "pic": "kosar", "x": 0.72, "y": 0.55, "s": 0.36, "fill": "alma"}, {"id": "ures", "pic": "kosar", "x": 0.3, "y": 0.55, "s": 0.36}],
     "lines": ["Két kosár van itt. Mama az üres kosarat kéri."], "prompt": "op_ures_q", "answer": "ures", "reply": ["op_ures"]},
    {"t": "home", "place": "market", "cast": [{"id": "emma", "x": 0.15, "sz": 0.8}], "props": [{"id": "basket", "e": "🧺", "x": 0.6, "y": 0.62, "s": 0.3}],
     "lines": [M("Tegyük tele a kosarat!"), "st_tedd_kosarba"], "items": ["alma", "banan", "korte", "eper"], "ask": True, "target": "basket"},
    ask("Milyen most a kosár?", "A kosár tele van.", props=[], cast=[{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "mama", "x": 0.72}]),
    {"t": "step", "lines": ["Emma kipipálja a listán, mit vettek. Rakd ki: alma!"], "step": {"t": "spell", "words": ["alma"], "n": 1}},
    {"t": "say", "place": "garden", "cast": [{"id": "emma", "x": 0.15}, {"id": "mama", "x": 0.4, "act": "sad"}, {"id": "elefant", "x": 0.78, "sz": 0.9}],
     "lines": [M("Jaj, de nehéz a tele kosár!"), "Jön az elefánt. Ő segít vinni.", "Az elefánt hátára egy madártoll száll."]},
    {"t": "find", "cast": [{"id": "elefant", "x": 0.3, "sz": 0.9}, {"id": "madartoll", "x": 0.75, "sz": 0.4}],
     "prompt": "op_nehez_q", "answer": "elefant", "among": ["madartoll"], "reply": ["op_nehez"]},
    {"t": "find", "prompt": "op_konnyu_q", "answer": "madartoll", "among": ["elefant"], "reply": ["op_konnyu"]},
    ask("Milyen az elefánt?", "Az elefánt nehéz."),
    rep("A madártoll könnyű."),
    {"t": "find", "place": "hall", "cast": [], "props": [{"id": "szeles", "pic": "ajto", "x": 0.3, "y": 0.5, "s": 0.36, "sx": 1.5}, {"id": "keskeny", "pic": "ajto", "x": 0.74, "y": 0.5, "s": 0.36, "sx": 0.6}],
     "lines": ["Hazaértek. Az elefánt behozza a kosarat."], "prompt": "op_szeles_q", "answer": "szeles", "reply": ["op_szeles", "st8_elefant_befer"]},
    rep("st8_elefant_befer", props=[], cast=[{"id": "emma", "x": 0.2, "act": "happy"}, {"id": "elefant", "x": 0.65, "sz": 0.9}]),
    {"t": "find", "cast": [], "props": [{"id": "szeles", "pic": "ajto", "x": 0.7, "y": 0.5, "s": 0.36, "sx": 1.5}, {"id": "keskeny", "pic": "ajto", "x": 0.28, "y": 0.5, "s": 0.36, "sx": 0.6}],
     "lines": ["A cica is be akar jönni. Neki elég a keskeny ajtó."], "prompt": "op_keskeny_q", "answer": "keskeny", "reply": ["op_keskeny", "st8_cica_befer"]},
    ask("Ki fér be a keskeny ajtón?", "A cica befér.", props=[], cast=[{"id": "emma", "x": 0.15}, {"id": "mama", "x": 0.4}, {"id": "elefant", "x": 0.75, "sz": 0.9}]),
    {"t": "say", "lines": [M("Köszönjük, elefánt! Tessék, egy alma.")]},
    rep("Köszönjük, elefánt!"),
    {"t": "reward", "lines": ["st8_kaptal_feher_ruha"]},
]},

# 4 ------------------------------------------------------------------ A törpe formái
{"id": "ch8_formak", "beats": [
    {"t": "say", "place": "playroom", "props": [], "cast": EMMA_TORPE_HAPPY, "lines": [T("st8_torpe_formai"), T("Házat építek belőlük.")]},
    ask(T("Segítesz nekem, Emma?"), "Igen, segítek!"),
    {"t": "meet", "props": [], "cast": cards("negyzet", "teglalap"), "lines": ["Ebből lesz a fal és az ajtó. Mik ezek?"],
     "prompt": "st_erintsd_meg", "who": ["negyzet", "teglalap"]},
    {"t": "find", "cast": cards("haromszog", "teglalap", "kor", "negyzet"), "lines": ["Most kell egy tető a házra."], "prompt": "q_haromszog",
     "answer": "haromszog", "among": ["teglalap", "kor", "negyzet"], "reply": ["st8_a_teto_haromszog"]},
    rep("st8_a_teto_haromszog", cast=EMMA_TORPE_HAPPY),
    {"t": "find", "cast": cards("negyzet", "kor", "teglalap", "haromszog"), "lines": ["Kész a ház! A törpe megéhezett. Tányért keres."], "prompt": "q_kor",
     "answer": "kor", "among": ["negyzet", "teglalap", "haromszog"], "reply": ["st8_a_tanyer_kor"]},
    ask("Milyen alakú a tányér?", "A tányér kör alakú.", cast=EMMA_TORPE),
    {"t": "step", "lines": ["Emma lerajzolja a házat. A tányér mellé odaírja: kör. Írd le!"], "step": {"t": "trace", "word": "kor"}},
    {"t": "find", "cast": cards("kup", "sziv", "korong", "csillag"), "lines": ["Este lett. A törpe felnéz az égre."], "prompt": "q_csillag",
     "answer": "csillag", "among": ["kup", "sziv", "korong"], "reply": ["st8_csillag_az_egen"]},
    rep("st8_csillag_az_egen", cast=EMMA_TORPE),
    {"t": "find", "cast": cards("nyil", "kor", "sziv", "kup"), "lines": ["A cica látogatóba jön. De merre van a ház?"], "prompt": "q_nyil",
     "answer": "nyil", "among": ["kor", "sziv", "kup"], "reply": ["st8_a_nyil_mutatja"]},
    ask("Mi mutatja az utat?", "A nyíl mutatja.", cast=[{"id": "emma", "x": 0.2}, {"id": "torpe", "x": 0.5, "sz": 0.5}, {"id": "cica", "x": 0.8, "act": "happy"}]),
    {"t": "say", "lines": [C("Megtaláltam! De szép ház!"), E("Teszek az ajtóra egy szívet.")]},
    {"t": "find", "cast": cards("kor", "sziv", "haromszog"), "prompt": "q_sziv", "answer": "sziv", "among": ["kor", "haromszog"], "reply": ["w_sziv"]},
    {"t": "step", "cast": [{"id": "emma", "x": 0.2, "act": "happy"}, {"id": "torpe", "x": 0.5, "sz": 0.5, "act": "happy"}, {"id": "cica", "x": 0.8, "act": "happy"}],
     "lines": ["A szív alá névtábla kerül. Rakd ki: szív!"], "step": {"t": "spell", "words": ["sziv"], "n": 1}},
    rep("De szép ház!"),
    {"t": "reward", "lines": ["st8_kaptal_csillag_csat"]},
]},

# 5 ------------------------------------------------------------------ Pöttyös, csíkos, foltos
{"id": "ch8_minta", "beats": [
    {"t": "say", "place": "bedroom", "props": [], "cast": [{"id": "emma", "x": 0.35}, {"id": "cica", "x": 0.72}],
     "lines": [E("Ma kerti buli lesz!"), "st8_mit_vegyunk_fel", "Emma kinyitja a szekrényt. Rá van írva: ruha."]},
    {"t": "step", "lines": ["Ezzel a betűvel kezdődik."], "step": {"t": "letter", "l": "r", "word": "ruha"}},
    {"t": "step", "lines": ["A cica szekrényén még nincs felirat. Rakd ki: ruha!"], "step": {"t": "spell", "words": ["ruha"], "n": 1}},
    {"t": "find", "cast": cards("csikos", "foltos", "pettyes"), "lines": ["Emma a pöttyös ruhát kéri."], "prompt": "st8_melyik_pottyos",
     "answer": "pettyes", "among": ["csikos", "foltos"], "reply": ["st8_pottyos_mint_katica"]},
    rep("st8_pottyos_mint_katica", cast=[{"id": "emma", "x": 0.35, "act": "happy"}, {"id": "cica", "x": 0.72}]),
    {"t": "find", "cast": cards("pettyes", "csikos", "foltos"), "lines": ["A cica csíkos sálat szeretne."], "prompt": "st8_melyik_csikos",
     "answer": "csikos", "among": ["pettyes", "foltos"], "reply": ["st8_csikos_mint_zebra"]},
    ask("Milyen a zebra?", "A zebra csíkos.", cast=[{"id": "emma", "x": 0.35}, {"id": "cica", "x": 0.72, "act": "happy"}]),
    {"t": "say", "place": "garden", "cast": [{"id": "emma", "x": 0.25}, {"id": "cica", "x": 0.7, "act": "sad"}],
     "lines": ["st8_cica_sarban", "Most a cica piszkos és foltos."]},
    ask("Milyen most a cica?", "A cica piszkos."),
    {"t": "drag", "lines": [E("Megmoslak, cica!")], "prompt": "Mivel mossuk meg?", "items": ["keksz", "szappan", "labda"], "answer": "szappan", "to": "cica",
     "then": {"cast": {"cica": {"act": "happy"}}}, "reply": ["A cica már tiszta."]},
    {"t": "drag", "lines": ["De a cica még vizes."], "prompt": "Mivel töröljük meg?", "items": ["torolkozo", "kalap", "alma"], "answer": "torolkozo", "to": "cica",
     "then": {"cast": {"cica": {"act": "happy"}}}, "reply": [C("Köszönöm, Emma!")]},
    rep("A cica már tiszta."),
    {"t": "find", "cast": cards("rongyos", "uj", "piszkos"), "lines": ["A cica sálja rongyos lett. Kell egy új sál!"], "prompt": "st8_melyik_uj",
     "answer": "uj", "among": ["rongyos", "piszkos"], "reply": ["st8_uj_ruha"]},
    rep("st8_uj_ruha", cast=[{"id": "emma", "x": 0.25, "act": "happy"}, {"id": "cica", "x": 0.7, "act": "happy"}]),
    {"t": "find", "cast": [], "props": [{"id": "lufi_piros", "x": 0.2, "y": 0.3, "s": 0.2, "say": "c_piros", "label": "lufi"}, {"id": "lufi_kek", "x": 0.45, "y": 0.22, "s": 0.2, "say": "c_kek", "label": "lufi"},
                                       {"id": "lufi_sarga", "x": 0.7, "y": 0.3, "s": 0.2, "say": "c_sarga", "label": "lufi"}],
     "lines": ["Kezdődik a buli! A cica sárga lufit kér."], "prompt": "qc_sarga", "answer": "lufi_sarga", "reply": ["c_sarga"]},
    {"t": "step", "props": [], "cast": [{"id": "emma", "x": 0.25, "act": "happy"}, {"id": "cica", "x": 0.7, "act": "happy"}],
     "lines": ["Emma ráírja a lufira, kié. Írd le: cica!"], "step": {"t": "trace", "word": "cica"}},
    ask("Milyen színű a cica lufija?", "A lufi sárga."),
    {"t": "reward", "lines": ["st8_kaptal_pottyos_masni"]},
]},

# 6 ------------------------------------------------------------------ Erős vagyok!
{"id": "ch8_torna", "beats": [
    {"t": "say", "place": "garden", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "dance"}, {"id": "torpe", "x": 0.72, "sz": 0.5, "act": "dance"}],
     "lines": ["st8_torna_ora", T("Kiírjuk a táblára, mi lesz ma!")]},
    {"t": "step", "lines": ["Rakd ki: torna!"], "step": {"t": "spell", "words": ["torna"], "n": 1}},
    {"t": "say", "lines": [T("Mondd utánam, Emma!"), T("st8_tornazzunk")]},
    rep("st8_tornazzunk"),
    {"t": "pet", "cast": [{"id": "emma", "x": 0.4, "act": "happy"}, {"id": "torpe", "x": 0.8, "sz": 0.5}], "lines": [T("st8_ugorj_haromszor")],
     "prompt": "st8_erintsd_emmat", "who": "emma", "times": 3, "reply": ["st8_harom"]},
    ask("Hányat ugrott Emma?", "Hármat ugrott."),
    {"t": "find", "cast": cards("tiz", "harom", "ot"), "lines": ["Most a kezüket tornáztatják."], "prompt": "st8_hany_ujj",
     "answer": "ot", "among": ["tiz", "harom"], "reply": ["st8_ot_ujj"]},
    rep("st8_ot_ujj", cast=EMMA_TORPE),
    {"t": "tap", "cast": [{"id": "emma", "x": 0.25}], "props": [{"id": "labda", "x": 0.6, "y": 0.7, "s": 0.2}],
     "lines": [T("st8_focizzunk")], "prompt": "st8_rugd_a_labdat", "target": "labda", "reply": ["st8_golt_lo"]},
    ask("Ki lőtt gólt?", "Emma lőtt gólt.", props=[], cast=EMMA_TORPE_HAPPY),
    {"t": "say", "cast": [{"id": "emma", "x": 0.2, "act": "dance"}, {"id": "kutya", "x": 0.55, "act": "run"}, {"id": "torpe", "x": 0.85, "sz": 0.5}],
     "lines": ["Jön a kutya is tornázni.", "st8_kutya_ugat", "st8_cica_suttog"]},
    {"t": "copy", "lines": [C("st_en_is")], "prompt": "st_vidd_cicat", "who": "cica",
     "copies": {"emma": "st_cica_tancol", "kutya": "st_cica_fut"}, "n": 2},
    {"t": "step", "cast": EMMA_TORPE_HAPPY, "lines": [T("Ügyes voltál! Kapsz egy érmet."), "Az éremre ráírjuk: erős. Írd le!"], "step": {"t": "trace", "word": "eros"}},
    ask(T("Milyen vagy, Emma?"), "Erős vagyok."),
    {"t": "say", "lines": ["st8_vilagbajnok"]},
    rep("st8_golt_lo"),
    {"t": "reward", "lines": ["st8_kaptal_sportmez"]},
]},

# 7 ------------------------------------------------------------------ Emlékszel?
{"id": "ch8_emlekszel", "beats": [
    {"t": "say", "place": "throne", "props": [], "cast": [{"id": "emma", "x": 0.2, "act": "sad"}, {"id": "torpe", "x": 0.5, "sz": 0.5}, {"id": "cica", "x": 0.8, "act": "run"}],
     "lines": ["Emma képet rajzolt a törpének.", "De jaj! A cica ráugrott, és a kép elszakadt.", E("Semmi baj. Rakjuk össze!")]},
    {"t": "puzzle", "pic": "pz_ch8_emlekszel", "name": "torpe"},
    ask(T("De szép kép! Ki van rajta?"), "A törpe és a cica.", cast=EMMA_TORPE_HAPPY),
    {"t": "find", "cast": [], "props": [{"id": "big", "pic": "cipo", "x": 0.3, "y": 0.55, "s": 0.4}, {"id": "small", "pic": "cipo", "x": 0.72, "y": 0.62, "s": 0.16}],
     "lines": ["A képen egy cipő is van.", "st8_emlekszel"], "prompt": "op_kicsi_q", "answer": "small", "reply": ["op_kicsi"]},
    rep("A kicsi cipő a törpéé.", props=[], cast=EMMA_TORPE),
    {"t": "find", "place": "station", "cast": [], "props": [{"id": "hosszu", "pic": "vonat", "x": 0.5, "y": 0.36, "s": 0.5, "n": 3}, {"id": "rovid", "pic": "vonat", "x": 0.5, "y": 0.62, "s": 0.22}],
     "lines": ["A vonat is rajta van. Emlékszel a vonatra?"], "prompt": "op_hosszu_q", "answer": "hosszu", "reply": ["op_hosszu"]},
    ask("Milyen volt a vonat?", "A vonat hosszú volt.", place="throne", props=[], cast=EMMA_TORPE),
    {"t": "find", "cast": cards("foltos", "pettyes", "csikos"), "lines": ["A cica sálja is látszik a képen."], "prompt": "st8_melyik_csikos",
     "answer": "csikos", "among": ["foltos", "pettyes"], "reply": ["st8_csikos_mint_zebra"]},
    rep("st8_csikos_mint_zebra", cast=EMMA_TORPE),
    {"t": "say", "lines": [E("Rajzolok még rá valamit, mert szeretlek!")]},
    {"t": "find", "cast": cards("kor", "sziv", "haromszog"), "prompt": "q_sziv", "answer": "sziv", "among": ["kor", "haromszog"], "reply": ["w_sziv"]},
    {"t": "step", "cast": EMMA_TORPE, "lines": ["Emma ráírja a képre, kié lesz. Írd le: törpe!"], "step": {"t": "trace", "word": "torpe"}},
    {"t": "step", "lines": ["Alá pedig a saját nevét írja. Rakd ki: Emma!"], "step": {"t": "spell", "words": ["emma"], "n": 1}},
    ask("Kinek rajzolt Emma képet?", "A törpének."),
    {"t": "meet", "cast": EMMA_TORPE, "lines": [T("Köszönöm, Emma! Kiteszem a falra."), "st8_te_vagy_a_legjobb"], "prompt": "st_erintsd_meg", "who": ["emma", "torpe"], "act": "dance"},
    rep("Te vagy a legjobb!"),
    {"t": "reward", "lines": ["st8_kaptal_aranykorona"]},
]},
]
