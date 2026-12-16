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


def find(ids, answer, prompt, reply, lines=(), **kw):
    return {"t": "find", "props": [], "cast": row(*ids), "lines": list(lines), "prompt": prompt, "answer": answer,
            "among": [i for i in ids if i != answer], "reply": reply, **kw}


def many(*pics):
    """Props: one or two group pictures (kutyak, lovak...) for a scene where the group has arrived."""
    xs = [0.5] if len(pics) == 1 else [0.27, 0.73]
    return [{"id": i, "pic": p, "x": x, "y": 0.55, "s": 0.4} for i, p, x in zip(("sok", "egy"), pics, xs)]


def sok(place, one, many, lines=(), left=True):
    """One or many: one animal is here, the story needs the whole group; she taps the group."""
    a, b = (0.15, 0.62) if left else (0.85, 0.38)
    return {"t": "find", "place": place, "cast": [], "lines": list(lines),
            "props": [{"id": "egy", "pic": one, "x": a, "y": 0.55, "s": 0.24, "say": "w_" + one},
                      {"id": "sok", "pic": many, "x": b, "y": 0.55, "s": 0.4}],
            "prompt": "q_" + many, "answer": "sok", "reply": ["st11_ezek_" + many]}


LESSONS = [
# 1 ------------------------------------------------------------------ Gyöngy a tenger alatt
# Goal: Emma dives for a pearl for mama; the fish send her to the octopus, the octopus to the shell, and she brings it home.
{"id": "ch11_merules", "beats": [
    {"t": "say", "place": "beach", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "cica", "x": 0.72}],
     "lines": [E("Gyöngyöt keresek mamának!"), "st11_merulunk"]},
    {"t": "say", "place": "underwater", "props": [], "cast": [{"id": "emma", "x": 0.14}, {"id": "hal", "x": 0.4, "sz": 0.5}, {"id": "aranyhal", "x": 0.64, "sz": 0.5}, {"id": "csikohal", "x": 0.87, "sz": 0.5}],
     "lines": ["Itt úszik a hal, az aranyhal és a csikóhal.", E("Halak, hol van a gyöngy?"), W("aranyhal", "Mi nem tudjuk. Kérdezd meg a polipot!")]},
    rep("A hal úszik a vízben."),
    find(["rak", "polip", "meduza"], "polip", "q_polip", ["st11_polip_nyolc"],
         lines=[E("A polip biztosan tudja, hol a gyöngy.")]),
    ask("Hány karja van a polipnak?", "Nyolc karja van."),
    {"t": "say", "cast": [{"id": "emma", "x": 0.25}, {"id": "polip", "x": 0.7, "sz": 0.8}], "props": [],
     "lines": [E("Polip, hol van a gyöngy?"), W("polip", "A gyöngy a kagylóban van.")]},
    {"t": "say", "cast": [{"id": "emma", "x": 0.18, "act": "scared"}, {"id": "meduza", "x": 0.45, "sz": 0.5}, {"id": "capa", "x": 0.78, "sz": 0.7}], "props": [],
     "lines": [E("Hol lehet a kagyló?"), W("meduza", "Lent van, a köveknél. De vigyázz!"), "st11_capa_jon", "Mindenki elbújik."]},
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
    {"t": "say", "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "mama", "x": 0.7, "act": "happy"}], "props": [],
     "lines": [E("Mama, ezt neked hoztam!"), M("Jaj, de szép gyöngy! Köszönöm!")]},
    rep("Mama, ezt neked hoztam!"),
    {"t": "reward", "lines": ["st11_kaptal_sello"]},
]},

# 2 ------------------------------------------------------------------ Potyautasok a hajón
# Goal: a boat trip with a ship's log: Emma writes in who she saw, and takes the stowaway duck home to its lake.
{"id": "ch11_nagyok", "beats": [
    {"t": "say", "place": "beach", "props": [], "cast": [{"id": "emma", "x": 0.3}, {"id": "papa", "x": 0.7}],
     "lines": [P("st11_hajokirandulas"), E("Kiket látunk a tengeren?")]},
    find(["foka", "rozmar", "balna", "delfin"], "balna", "st11_ki_a_legnagyobb", ["st11_balna_a_legnagyobb"],
         lines=["Fóka, rozmár, delfin és bálna úszik ott."], place="beach"),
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
    find(["krokodil", "hattyu", "beka"], "beka", "Ki brekeg?", ["st11_beka_brekeg"],
         lines=["A tóban hattyú, béka és krokodil lakik.", "Valaki hangosan köszön a kacsának."], place="garden"),
    rep("st11_beka_brekeg"),
    {"t": "step", "lines": ["A hattyú a kacsa mellett úszik.", E("Őt is beírom a hajónaplóba."), "Rakd ki: hattyú!"],
     "step": {"t": "spell", "words": ["hattyu"], "n": 1}},
    {"t": "step", "lines": ["És ki volt a legnagyobb? Írd be: bálna!"], "step": {"t": "trace", "word": "balna"}},
    rep("A hattyú úszik a tavon."),
    {"t": "reward", "lines": ["st11_kaptal_matroz_sapka"]},
]},

# 3 ------------------------------------------------------------------ Hal a cicának
# Goal: the cat is hungry and wants fish for dinner; papa and Emma mend the rod, catch a fish and the cat gets it.
{"id": "ch11_horgasz", "beats": [
    {"t": "say", "place": "beach", "props": [], "cast": [{"id": "papa", "x": 0.25}, {"id": "emma", "x": 0.55}, {"id": "cica", "x": 0.85, "sz": 0.7, "act": "sad"}],
     "lines": ["A cica éhes. Halat kér vacsorára.", P("st11_horgaszunk"), E("Mi kell a horgászathoz?")]},
    {"t": "say", "cast": [{"id": "papa", "x": 0.13}] + [{**c, "x": 0.4 + 0.23 * k, "sz": 0.45} for k, c in enumerate(row("pecabot", "horog", "boja"))], "props": [],
     "lines": [P("Pecabot, horog és bója kell.")]},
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
    find(["nyelvhal", "lazac", "pisztrang"], "pisztrang", "q_pisztrang", ["st11_pisztrang_patak", "Visszaengedjük."],
         lines=["Még három halat fogtunk!", "Lazacot, nyelvhalat és pisztrángot.", P("A pisztráng nem ide való. Engedjük el!")]),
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
# Goal: the farm gate was left open and the animals ran off; Emma and the dogs find every group and take them home.
{"id": "ch11_sok1", "beats": [
    {"t": "say", "place": "farm", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "sad"}, {"id": "cica", "x": 0.72}],
     "lines": ["Nyitva maradt a kapu. Az állatok kiszöktek!", E("Keressük meg őket!")]},
    sok("farm", "kutya", "kutyak", [E("Egy kutya kevés. Hívjuk az összes kutyát!")]),
    ask("Kik segítenek keresni?", "A kutyák segítenek."),
    sok("farm", "lo", "lovak", ["A kutyák ugatnak. Egy ló a kapunál áll.", E("De hol a többi ló?")]),
    rep("st11_ezek_lovak"),
    {"t": "step", "lines": [E("Felírom a listára, ki van meg."), "Rakd ki: ló!"], "step": {"t": "spell", "words": ["lo"], "n": 1}},
    {"t": "say", "place": "farm", "cast": [], "props": many("tehenek", "malacok"),
     "lines": ["Valakik bőgnek a réten.", "st11_ezek_tehenek", "A sárban is röfög valaki.", "st11_ezek_malacok"]},
    ask("Egy malac van, vagy sok?", "Sok malac van."),
    {"t": "step", "lines": ["Hápogás hallatszik a tóról.", "A kacsák is megvannak. Írd fel a listára: kacsa!"], "step": {"t": "trace", "word": "kacsa"}},
    sok("farm", "barany", "baranyok", ["A dombon kecskék mekegnek. Köztük sír egy bárány.", E("Ne sírj! Megkeressük a többi bárányt.")], left=False),
    rep("st11_ezek_baranyok"),
    {"t": "home", "place": "farm", "cast": [{"id": "cica", "x": 0.85, "sz": 0.6}], "props": [{"id": "barn", "e": " ", "x": 0.5, "y": 0.6, "s": 0.4}],
     "lines": [E("Megvannak! Most menjenek haza az istállóba."), "st_vidd_haza"], "items": ["lo", "tehen", "malac", "kacsa"], "target": "barn",
     "then": {"cast": {"cica": {"act": "happy"}}}},
    {"t": "say", "place": "farm", "cast": [{"id": "cica", "x": 0.2, "sz": 0.6, "act": "happy"}], "props": many("egerek"),
     "lines": [C("Én is találtam valakit az istállóban!"), "st11_ezek_egerek"]},
    ask("Mit talált a cica?", "A cica egereket talált."),
    {"t": "say", "cast": [{"id": "emma", "x": 0.2, "act": "happy"}], "props": many("macskak"),
     "lines": ["Az egerek elszaladnak. A macskák kergetik őket.", E("Bezárom a kaput. Most már mindenki itthon van.")]},
    rep("Minden állat megvan!"),
    {"t": "reward", "lines": ["st11_kaptal_kagylo"]},
]},

# 5 ------------------------------------------------------------------ Sok vendég uzsonnára
# Goal: Emma invites one zebra for a snack, but crowds of animals come; she and mama must find enough food for all.
{"id": "ch11_sok2", "beats": [
    {"t": "say", "place": "zoo", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}],
     "lines": ["st11_allatkertben_sok", E("Meghívok egy zebrát uzsonnára!")]},
    {"t": "step", "lines": ["Írjunk neki meghívót! Most írd le: zebra!"], "step": {"t": "trace", "word": "zebra"}},
    sok("zoo", "zebra", "zebrak", ["Egy zebrát hívtunk. De nézd, mennyien jönnek!"]),
    ask("Egy zebra jött, vagy sok?", "Sok zebra jött."),
    {"t": "say", "place": "zoo", "cast": [], "props": many("elefantok", "zsirafok"),
     "lines": ["A zebrák szóltak a barátaiknak is.", "st11_ezek_elefantok", "Hosszú nyakak hajolnak a kerítés fölé.", "st11_ezek_zsirafok"]},
    rep("st11_ezek_zsirafok"),
    sok("zoo", "oroszlan", "oroszlanok", ["A fáról majmok ugrálnak le. Az erdőből medvék jönnek.", "Hangos bőgés hallatszik. Kik jönnek még?"], left=False),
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
    {"t": "say", "place": "kitchen", "cast": [{"id": "mama", "x": 0.15}], "props": many("kiflik"),
     "lines": [M("Kell még valami finom az almához."), "st11_ezek_kiflik"]},
    rep("st11_ezek_kiflik"),
    {"t": "step", "lines": [M("Írjuk fel az étlapra, mi lesz az uzsonna!"), "Rakd ki: kifli!"], "step": {"t": "spell", "words": ["kifli"], "n": 1}},
    {"t": "say", "cast": [{"id": "emma", "x": 0.15, "act": "happy"}], "props": many("kanalak"),
     "lines": ["Terítsünk meg! Mindenki kap egy kanalat.", "st11_ezek_kanalak", "Jut mindenkinek. Kezdődhet az uzsonna!"]},
    rep("Jó étvágyat, állatok!"),
    {"t": "reward", "lines": ["st11_kaptal_korall"]},
]},

# 6 ------------------------------------------------------------------ A polip kincsesládája
# Goal: Emma finds a treasure chest that is too heavy; the octopus ties it, the whale, papa's rod and the seals get it ashore, and she opens it.
{"id": "ch11_emlekszel", "beats": [
    {"t": "say", "place": "underwater", "cast": [{"id": "emma", "x": 0.25, "act": "sad"}],
     "props": [{"id": "kincseslada", "x": 0.62, "y": 0.66, "s": 0.3}],
     "lines": ["Emma kincsesládát talált a tenger alatt.", "De a láda nagyon nehéz.", E("Nem bírom el! Ki segít kivinni a partra?")]},
    find(["polip", "capa", "csikohal"], "polip", "st11_kinek_nyolc_karja", ["st11_polip_nyolc"],
         lines=[E("Kötelet kell kötni rá. Ahhoz sok kar kell."), "st11_emlekszel"], place="underwater"),
    ask("Hány karja van a polipnak?", "Nyolc karja van."),
    {"t": "say", "cast": [{"id": "emma", "x": 0.2}, {"id": "polip", "x": 0.82, "sz": 0.7, "act": "happy"}],
     "props": [{"id": "kincseslada", "x": 0.52, "y": 0.66, "s": 0.3}],
     "lines": [W("polip", "Megkötöm a kötelet mind a nyolc karommal."), E("Kész a csomó! De ki húzza fel a ládát?")]},
    find(["foka", "balna", "delfin"], "balna", "st11_ki_a_legnagyobb", ["st11_balna_a_legnagyobb"],
         lines=["Ehhez nagyon nagy és erős állat kell."], place="beach"),
    rep("st11_balna_a_legnagyobb"),
    {"t": "say", "place": "beach", "props": [], "cast": [{"id": "balna", "x": 0.22, "sz": 0.8}, {"id": "emma", "x": 0.58}, {"id": "papa", "x": 0.85}],
     "lines": ["A bálna húzza, húzza. A láda már a part mellett van.", "De itt sekély a víz. A bálna nem jöhet közelebb.",
               P("Majd én kihúzom! Itt van, amivel horgászunk.")]},
    ask("st11_mivel_horgaszunk", "Pecabottal horgászunk."),
    {"t": "tap", "cast": [{"id": "papa", "x": 0.25}], "props": [{"id": "boja", "x": 0.65, "y": 0.5, "s": 0.22}],
     "lines": ["Papa bedobja a horgot a vízbe.", P("st11_figyeld_a_bojat")], "prompt": "st11_ha_mozog", "target": "boja",
     "reply": ["A horog elkapta a kötelet!"]},
    {"t": "say", "cast": [{"id": "papa", "x": 0.25, "act": "sad"}, {"id": "emma", "x": 0.6}], "props": [],
     "lines": ["Papa és Emma húzza a kötelet. A láda meg sem mozdul.", P("Nehéz! Valakinek tolnia is kell a vízből.")]},
    sok("beach", "foka", "fokak", ["Jön egy fóka, és tolja. De egy fóka kevés.", E("Hívjuk az összes fókát!")]),
    rep("st11_ezek_fokak"),
    {"t": "say", "place": "beach", "cast": [{"id": "papa", "x": 0.15}, {"id": "emma", "x": 0.4, "act": "happy"}],
     "props": [{"id": "kincseslada", "x": 0.72, "y": 0.66, "s": 0.3}],
     "lines": ["A fókák tolják, papa és Emma húzza.", "Hopp! A láda kint van a homokon."]},
    ask("Kik tolták ki a ládát?", "A fókák tolták ki."),
    {"t": "step", "lines": ["A ládán betűzár van. Egy polip képe van rajta.", "Rakd ki a zárra: polip!"], "step": {"t": "spell", "words": ["polip"], "n": 1}},
    {"t": "step", "lines": ["A zár másik képe egy csiga.", "Írd le: csiga!"], "step": {"t": "trace", "word": "csiga"}},
    {"t": "tap", "place": "beach", "cast": [{"id": "emma", "x": 0.2}], "props": [{"id": "kincseslada", "x": 0.58, "y": 0.62, "s": 0.36}],
     "lines": ["Kattant a zár!"], "prompt": "Nyisd ki a ládát!", "target": "kincseslada", "reply": ["Egy gyöngyös tiara van benne!"]},
    rep("Köszönöm, hogy segítettetek!"),
    {"t": "reward", "lines": ["st11_kaptal_tiara"]},
]},
]
