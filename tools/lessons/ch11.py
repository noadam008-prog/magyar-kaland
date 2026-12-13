# Chapter 11 – "A tenger alatt", rewritten as connected stories (rules: README.md).
#
# New letters: CS (lesson 1, csikóhal) and Ú (lesson 2, úszik); used again in hattyú, kacsa, csiga.

E = lambda t: {"k": t, "who": "emma"}
P = lambda t: {"k": t, "who": "papa"}
M = lambda t: {"k": t, "who": "mama"}
C = lambda t: {"k": t, "who": "cica"}
W = lambda who, t: {"k": t, "who": who}


def rep(text, **kw):
    return {"t": "repeat", "lines": ["mondd", text], "clip": text, **kw}


def ask(q, a, **kw):
    return {"t": "ask", "lines": [q], "clip": a, **kw}


def row(*ids):
    """Characters side by side, as the original meet/find beats place them."""
    n = len(ids)
    return [{"id": i, "x": (2 * k + 1) / (2 * n), "sz": 0.56} for k, i in enumerate(ids)]


def meet(ids, lines, **kw):
    return {"t": "meet", "props": [], "cast": row(*ids), "lines": lines, "prompt": "st_erintsd_meg", "who": list(ids), **kw}


def find(ids, answer, prompt, reply, lines=(), **kw):
    return {"t": "find", "props": [], "cast": row(*ids), "lines": list(lines), "prompt": prompt, "answer": answer,
            "among": [i for i in ids if i != answer], "reply": reply, **kw}


def sok(place, one, many, lines=(), left=True):
    """One or many: a single picture and a group; she taps the group (as in the original lessons)."""
    a, b = (0.15, 0.62) if left else (0.85, 0.38)
    return {"t": "find", "place": place, "cast": [], "lines": list(lines),
            "props": [{"id": "egy", "pic": one, "x": a, "y": 0.55, "s": 0.24, "say": "w_" + one},
                      {"id": "sok", "pic": many, "x": b, "y": 0.55, "s": 0.4}],
            "prompt": "q_" + many, "answer": "sok", "reply": ["st11_ezek_" + many]}


LESSONS = [
# 1 ------------------------------------------------------------------ Gyöngy a tenger alatt
{"id": "ch11_merules", "beats": [
    {"t": "say", "place": "beach", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "cica", "x": 0.72}],
     "lines": [E("Gyöngyöt keresek mamának!"), "st11_merulunk"]},
    meet(["hal", "aranyhal", "csikohal", "polip"], ["Kik úsznak itt?"], place="underwater"),
    rep("A hal úszik a vízben."),
    find(["rak", "polip", "meduza", "kagylo"], "polip", "q_polip", ["st11_polip_nyolc"],
         lines=[E("A polip biztosan tudja, hol a gyöngy.")]),
    ask("Hány karja van a polipnak?", "Nyolc karja van."),
    {"t": "say", "cast": [{"id": "emma", "x": 0.25}, {"id": "polip", "x": 0.7, "sz": 0.8}], "props": [],
     "lines": [E("Polip, hol van a gyöngy?"), W("polip", "A gyöngy a kagylóban van.")]},
    meet(["meduza", "rak", "kagylo", "capa"], [E("Hol lehet a kagyló?"), "st11_meg_tenger"]),
    {"t": "say", "cast": [{"id": "emma", "x": 0.25, "act": "scared"}, {"id": "capa", "x": 0.7, "sz": 0.7}], "props": [],
     "lines": ["st11_capa_jon", "Mindenki elbújik."]},
    {"t": "seek", "place": "underwater", "cast": [], "props": [], "lines": ["st11_bujjunk_el"],
     "spots": [{"pic": "kagylo", "x": 0.22, "y": 0.72, "s": 0.28},
               {"pic": "ko", "x": 0.55, "y": 0.78, "s": 0.28, "hide": "rak", "line": "st11_rak_ko_alatt"},
               {"pic": "hinar", "x": 0.84, "y": 0.6, "s": 0.3, "hide": "csikohal", "line": "st11_csikohal_hinarban"}],
     "order": ["rak", "csikohal"]},
    ask("Hol volt a rák?", "A rák a kő alatt volt."),
    {"t": "say", "cast": [{"id": "emma", "x": 0.2}, {"id": "csikohal", "x": 0.45, "sz": 0.5}, {"id": "capa", "x": 0.78, "sz": 0.7, "act": "happy"}], "props": [],
     "lines": [W("capa", "Ne féljetek! Csak játszani akarok."), W("csikohal", "Akkor játsszunk! Írd le a nevemet a homokba!")]},
    {"t": "step", "lines": ["Milyen betűvel kezdődik a csikóhal neve?"], "step": {"t": "letter", "l": "cs", "word": "csikohal"}},
    rep("A cápa csak játszani akar."),
    {"t": "pet", "props": [], "cast": [{"id": "emma", "x": 0.25}, {"id": "kagylo", "x": 0.68, "sz": 0.5}], "lines": [E("Ott a kagyló! Kopogok rajta.")],
     "prompt": "Érintsd meg a kagylót háromszor!", "who": "kagylo", "times": 3, "then": {"cast": {"emma": {"act": "happy"}}},
     "reply": ["Kinyílt a kagyló. Itt a gyöngy!"]},
    ask("Hol volt a gyöngy?", "A kagylóban volt."),
    {"t": "say", "place": "beach", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "cica", "x": 0.72, "act": "happy"}],
     "lines": [E("Megvan a gyöngy! Köszönöm, halak!")]},
    {"t": "step", "lines": ["Emma a parti homokba is ír. Rakd ki: hal!"], "step": {"t": "spell", "words": ["hal"], "n": 1}},
    rep("st11_polip_nyolc"),
    {"t": "reward", "lines": ["st11_kaptal_sello"]},
]},

# 2 ------------------------------------------------------------------ Potyautasok a hajón
{"id": "ch11_nagyok", "beats": [
    {"t": "say", "place": "beach", "props": [], "cast": [{"id": "emma", "x": 0.3}, {"id": "papa", "x": 0.7}],
     "lines": [P("st11_hajokirandulas"), E("Kiket látunk a tengeren?")]},
    meet(["balna", "delfin", "foka", "rozmar"], [], place="beach"),
    find(["foka", "rozmar", "balna", "delfin"], "balna", "st11_ki_a_legnagyobb", ["st11_balna_a_legnagyobb"]),
    ask("Melyik a legnagyobb?", "st11_balna_a_legnagyobb"),
    {"t": "step", "lines": ["A bálna a hajó mellett úszik.", E("Beírom a hajónaplóba: úszik!")], "step": {"t": "letter", "l": "ú", "word": "uszik"}},
    rep("A bálna úszik."),
    {"t": "say", "props": [], "cast": [{"id": "delfin", "x": 0.5, "act": "dance"}], "lines": ["st11_delfin_ugrik"]},
    ask("Mit csinál a delfin?", "Kiugrik a vízből."),
    {"t": "say", "cast": [{"id": "papa", "x": 0.15}, {"id": "kutya", "x": 0.4}, {"id": "kacsa", "x": 0.62, "sz": 0.5}, {"id": "liba", "x": 0.85, "sz": 0.5}], "props": [],
     "lines": ["Hápogás a hajón! Valakik felszöktek.", P("Ti nem a tengerben laktok! Ki hol lakik?")]},
    {"t": "sort", "bins": [{"world": "viz", "icon": "balna", "items": ["balna", "delfin", "foka"]},
                           {"world": "tanya", "icon": "tehen", "items": ["kutya", "kacsa", "liba"]}]},
    ask("Hol lakik a delfin?", "A delfin a vízben lakik."),
    {"t": "say", "place": "garden", "props": [], "cast": [{"id": "emma", "x": 0.25}, {"id": "papa", "x": 0.55}, {"id": "kacsa", "x": 0.85, "sz": 0.5}],
     "lines": [P("Hazavisszük a kacsát a tóhoz."), "st11_a_tonal"]},
    meet(["beka", "hattyu", "krokodil", "palma"], ["Kik várják a kacsát?"], place="garden"),
    find(["krokodil", "hattyu", "beka"], "beka", "Ki brekeg?", ["st11_beka_brekeg"], lines=["Valaki hangosan köszön a kacsának."]),
    rep("st11_beka_brekeg"),
    {"t": "step", "lines": ["A hattyú a kacsa mellett úszik.", E("Őt is beírom a hajónaplóba."), "Rakd ki: hattyú!"],
     "step": {"t": "spell", "words": ["hattyu"], "n": 1}},
    {"t": "step", "lines": ["És ki volt a legnagyobb? Írd be: bálna!"], "step": {"t": "trace", "word": "balna"}},
    rep("A hattyú úszik a tavon."),
    {"t": "reward", "lines": ["st11_kaptal_matroz_sapka"]},
]},

# 3 ------------------------------------------------------------------ Hal a cicának
{"id": "ch11_horgasz", "beats": [
    {"t": "say", "place": "beach", "props": [], "cast": [{"id": "papa", "x": 0.25}, {"id": "emma", "x": 0.55}, {"id": "cica", "x": 0.85, "sz": 0.7, "act": "sad"}],
     "lines": ["A cica éhes. Halat kér vacsorára.", P("st11_horgaszunk"), E("Mi kell a horgászathoz?")]},
    meet(["pecabot", "horog", "boja"], [], place="beach"),
    ask("st11_mivel_horgaszunk", "Pecabottal horgászunk."),
    {"t": "say", "cast": [{"id": "papa", "x": 0.3, "act": "sad"}, {"id": "emma", "x": 0.7}], "props": [],
     "lines": [P("Jaj! A pecabot szétesett a táskában."), E("Semmi baj. Rakjuk össze!")]},
    {"t": "puzzle", "pic": "pz_ch11_horgasz", "name": "pecabot"},
    rep("Kész a pecabot!"),
    {"t": "say", "cast": [{"id": "papa", "x": 0.25}, {"id": "emma", "x": 0.5}], "props": [{"id": "boja", "x": 0.75, "y": 0.5, "s": 0.22}],
     "lines": ["Papa bedobja a horgot a vízbe.", P("st11_figyeld_a_bojat")]},
    rep("st11_figyeld_a_bojat"),
    {"t": "tap", "cast": [{"id": "papa", "x": 0.25}], "props": [{"id": "boja", "x": 0.65, "y": 0.5, "s": 0.22}],
     "lines": ["Pszt! Csendben várunk."], "prompt": "st11_ha_mozog", "target": "boja", "reply": ["st11_kapas"]},
    meet(["lazac", "pisztrang", "nyelvhal"], ["Még három halat fogtunk!", "st11_milyen_hal"]),
    find(["nyelvhal", "lazac", "pisztrang"], "pisztrang", "q_pisztrang", ["st11_pisztrang_patak", "Visszaengedjük."],
         lines=[P("A pisztráng nem ide való. Engedjük el!")]),
    ask("Hol él a pisztráng?", "st11_pisztrang_patak"),
    {"t": "step", "lines": [P("Írjuk be a horgásznaplóba, mit fogtunk!"), "Rakd ki: hal!"], "step": {"t": "spell", "words": ["hal"], "n": 1}},
    {"t": "step", "lines": ["Azt is beírjuk, mi jelzett. Írd le: bója!"], "step": {"t": "trace", "word": "boja"}},
    {"t": "say", "cast": [{"id": "cica", "x": 0.5, "act": "happy"}], "props": [], "lines": ["Otthon megsütjük a halat.", "st11_cica_dorombol"]},
    ask("Mit kap a cica vacsorára?", "A cica halat kap."),
    {"t": "pet", "cast": [{"id": "emma", "x": 0.28}, {"id": "cica", "x": 0.7, "act": "happy"}], "props": [], "lines": [C("Miau! Köszönöm a halat!")],
     "prompt": "st_simogasd", "who": "cica", "times": 3, "then": {"cast": {"cica": {"act": "happy"}}}},
    rep("Jó étvágyat, cica!"),
    {"t": "reward", "lines": ["st11_kaptal_matroz_ruha"]},
]},

# 4 ------------------------------------------------------------------ Kiszöktek az állatok
{"id": "ch11_sok1", "beats": [
    {"t": "say", "place": "farm", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "sad"}, {"id": "cica", "x": 0.72}],
     "lines": ["Nyitva maradt a kapu. Az állatok kiszöktek!", E("Keressük meg őket!"), "st11_egy_es_sok"]},
    sok("farm", "kutya", "kutyak", ["Egy kutya segít keresni. Vagy több?"]),
    ask("Mik ezek?", "Ezek kutyák."),
    sok("farm", "lo", "lovak", ["A kutyák ugatnak. Megtalálták a lovakat!"]),
    rep("st11_ezek_lovak"),
    {"t": "step", "lines": [E("Felírom a listára, ki van meg."), "Rakd ki: ló!"], "step": {"t": "spell", "words": ["lo"], "n": 1}},
    sok("farm", "tehen", "tehenek", ["Valakik bőgnek a réten."], left=False),
    sok("farm", "malac", "malacok", ["A sárban is röfög valaki."]),
    ask("Egy malac van, vagy sok?", "Sok malac van."),
    sok("farm", "kacsa", "kacsak", ["Hápogás hallatszik a tóról."], left=False),
    {"t": "step", "lines": ["A kacsák is megvannak. Írd fel a listára: kacsa!"], "step": {"t": "trace", "word": "kacsa"}},
    {"t": "home", "place": "farm", "cast": [{"id": "cica", "x": 0.85, "sz": 0.6}], "props": [{"id": "barn", "e": " ", "x": 0.5, "y": 0.6, "s": 0.4}],
     "lines": [E("Megvannak! Most menjenek haza az istállóba."), "st_vidd_haza"], "items": ["lo", "tehen", "malac", "kacsa"], "target": "barn",
     "then": {"cast": {"cica": {"act": "happy"}}}},
    sok("farm", "kecske", "kecskek", ["A dombon még mekeg valaki."]),
    sok("farm", "barany", "baranyok", ["Mellettük fehér, puha állatok állnak."], left=False),
    rep("st11_ezek_baranyok"),
    sok("farm", "eger", "egerek", [C("Én is találtam valakit az istállóban!")]),
    ask("Mit talált a cica?", "A cica egereket talált."),
    sok("farm", "macska", "macskak", ["Az egerek elszaladnak. Kik kergetik őket?"], left=False),
    rep("Minden állat megvan!"),
    {"t": "reward", "lines": ["st11_kaptal_kagylo"]},
]},

# 5 ------------------------------------------------------------------ Sok vendég uzsonnára
{"id": "ch11_sok2", "beats": [
    {"t": "say", "place": "zoo", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}],
     "lines": ["st11_allatkertben_sok", E("Meghívok egy zebrát uzsonnára!")]},
    {"t": "step", "lines": ["Írjunk neki meghívót! Most írd le: zebra!"], "step": {"t": "trace", "word": "zebra"}},
    sok("zoo", "zebra", "zebrak", ["Egy zebrát hívtunk. De nézd, mennyien jönnek!"]),
    ask("Mik ezek?", "Ezek zebrák."),
    sok("zoo", "elefant", "elefantok", ["A zebrák szóltak a barátaiknak is."], left=False),
    sok("zoo", "zsiraf", "zsirafok", ["Hosszú nyakak hajolnak a kerítés fölé."]),
    rep("st11_ezek_zsirafok"),
    sok("zoo", "majom", "majmok", ["Valakik a fáról ugrálnak le."], left=False),
    sok("forest", "medve", "medvek", ["Az erdőből is jönnek vendégek."]),
    sok("zoo", "oroszlan", "oroszlanok", ["Hangos bőgés hallatszik."], left=False),
    ask("Egy oroszlán jön, vagy sok?", "Sok oroszlán jön."),
    {"t": "say", "place": "zoo", "props": [], "cast": [{"id": "emma", "x": 0.35, "act": "scared"}],
     "lines": ["Jönnek a tevék, a farkasok és a fókák is.", E("Jaj, de sok vendég! Mit adunk nekik enni?")]},
    {"t": "say", "place": "kitchen", "props": [], "cast": [{"id": "emma", "x": 0.25}, {"id": "mama", "x": 0.65}],
     "lines": [M("st11_otthon_is"), M("Nézzünk körül a konyhában!")]},
    sok("kitchen", "alma", "almak", ["Egy alma kevés ennyi vendégnek."]),
    {"t": "count", "place": "kitchen", "props": [], "cast": [{"id": "mama", "x": 0.7}], "lines": [M("Négy almát kérek a tálra.")],
     "prompt": "Adj mamának négy almát!", "item": "alma", "to": "mama", "n": 4, "then": {"cast": {"mama": {"act": "happy"}}},
     "reply": [M("Köszönöm, Emma!")]},
    ask("Hány almát kért mama?", "Négy almát kért."),
    sok("kitchen", "kifli", "kiflik", ["Kell még valami finom az almához."], left=False),
    rep("st11_ezek_kiflik"),
    {"t": "step", "lines": [M("Írjuk fel az étlapra, mi lesz az uzsonna!"), "Rakd ki: kifli!"], "step": {"t": "spell", "words": ["kifli"], "n": 1}},
    sok("kitchen", "kanal", "kanalak", ["Terítsünk meg! Mindenki kap egy kanalat."]),
    rep("Jó étvágyat, állatok!"),
    {"t": "reward", "lines": ["st11_kaptal_korall"]},
]},

# 6 ------------------------------------------------------------------ A polip kincsesládája
{"id": "ch11_emlekszel", "beats": [
    {"t": "say", "place": "underwater", "cast": [{"id": "emma", "x": 0.2, "act": "happy"}, {"id": "polip", "x": 0.82, "sz": 0.7}],
     "props": [{"id": "kincseslada", "x": 0.52, "y": 0.66, "s": 0.3}],
     "lines": ["Emma kincsesládát talált a tenger alatt.", W("polip", "Én őrzöm! Kinyitom, ha mindenre emlékszel."), "st11_emlekszel"]},
    find(["polip", "capa", "csikohal"], "polip", "st11_kinek_nyolc_karja", ["st11_polip_nyolc"], place="underwater"),
    ask("Hány karja van a polipnak?", "Nyolc karja van."),
    find(["foka", "balna", "delfin"], "balna", "st11_ki_a_legnagyobb", ["st11_balna_a_legnagyobb"],
         lines=["Jó válasz! Jön a második kérdés."], place="beach"),
    rep("st11_balna_a_legnagyobb"),
    find(["boja", "pecabot", "horog"], "pecabot", "st11_mivel_horgaszunk", ["Pecabottal horgászunk."],
         lines=["A harmadik kérdés a horgászatról szól."], place="beach"),
    ask("Mit fogtunk a pecabottal?", "Halat fogtunk."),
    {"t": "say", "place": "underwater", "cast": [{"id": "emma", "x": 0.2}, {"id": "polip", "x": 0.82, "sz": 0.7, "act": "happy"}],
     "props": [{"id": "kincseslada", "x": 0.52, "y": 0.66, "s": 0.3}],
     "lines": [W("polip", "Ügyes vagy! Most tudod-e, ki hol lakik?")]},
    {"t": "sort", "bins": [{"world": "viz", "icon": "balna", "items": ["polip", "capa", "foka"]},
                           {"world": "tanya", "icon": "tehen", "items": ["barany", "eger", "tehen"]}]},
    ask("Hol lakik a cápa?", "A cápa a vízben lakik."),
    sok("farm", "malac", "malacok", ["A tehén hazament a tanyára. Kik várják ott?"], left=False),
    rep("st11_ezek_malacok"),
    sok("zoo", "zebra", "zebrak", ["És kik integetnek az állatkertből?"]),
    {"t": "say", "place": "underwater", "cast": [{"id": "emma", "x": 0.2}, {"id": "polip", "x": 0.82, "sz": 0.7, "act": "happy"}],
     "props": [{"id": "kincseslada", "x": 0.52, "y": 0.66, "s": 0.3}],
     "lines": [W("polip", "Mindenre emlékszel! Már csak a jelszó kell."), W("polip", "Az első szó az én nevem.")]},
    {"t": "step", "lines": ["Rakd ki a zárra: polip!"], "step": {"t": "spell", "words": ["polip"], "n": 1}},
    {"t": "step", "lines": [W("polip", "A második szó: csiga."), "Írd le: csiga!"], "step": {"t": "trace", "word": "csiga"}},
    {"t": "tap", "place": "underwater", "cast": [{"id": "emma", "x": 0.2}], "props": [{"id": "kincseslada", "x": 0.58, "y": 0.62, "s": 0.36}],
     "lines": ["Kattant a zár!"], "prompt": "Nyisd ki a ládát!", "target": "kincseslada", "reply": ["Egy gyöngyös tiara van benne!"]},
    rep("Köszönöm, polip!"),
    {"t": "reward", "lines": ["st11_kaptal_tiara"]},
]},
]
