# Chapter 10 – "Az állatkertben", rewritten as connected stories (rules: README.md).
#
# New letters: ZS (lesson 1, zsiráf) and Ó (lesson 3, hó); used again in ló, gólya, fóka.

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


LESSONS = [
# 1 ------------------------------------------------------------------ A zsiráf névtáblája
{"id": "ch10_szavanna", "beats": [
    {"t": "say", "place": "zoo", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "papa", "x": 0.7}],
     "lines": [P("st10_allatkert"), E("Nézd, papa! Kik ezek?")]},
    meet(["elefant", "zsiraf", "zebra", "vizilo"], [], place="zoo"),
    find(["zebra", "elefant", "vizilo", "zsiraf"], "zsiraf", "st10_ki_a_legmagasabb", ["st10_zsiraf_magas"]),
    ask("Milyen a zsiráf?", "st10_zsiraf_magas"),
    {"t": "say", "cast": [{"id": "emma", "x": 0.25}, {"id": "zsiraf", "x": 0.68, "sz": 0.8, "act": "sad"}], "props": [],
     "lines": ["A zsiráf szomorú. Leesett a névtáblája.", E("Ne sírj, zsiráf! Írok neked újat.")]},
    {"t": "step", "lines": ["Milyen betűvel kezdődik a neve?"], "step": {"t": "letter", "l": "zs", "word": "zsiraf"}},
    {"t": "step", "lines": ["Most rakd ki a táblára: zsiráf!"], "step": {"t": "spell", "words": ["zsiraf"], "n": 1}},
    {"t": "say", "cast": [{"id": "emma", "x": 0.25, "act": "happy"}, {"id": "zsiraf", "x": 0.68, "sz": 0.8, "act": "happy"}],
     "lines": [W("zsiraf", "Köszönöm, Emma! Megvan a nevem.")]},
    rep("A zsiráf örül a táblának."),
    meet(["ormany", "agyar"], [E("Az elefánt is idejött. Mije van neki?")], reply=["st10_elefant_orranya"]),
    ask("Mije van az elefántnak?", "Hosszú ormánya van."),
    {"t": "count", "cast": [{"id": "papa", "x": 0.25}, {"id": "elefant", "x": 0.72, "sz": 0.8}], "props": [],
     "lines": [P("Az elefánt éhes. Három almát kér.")], "prompt": "Adj papának három almát!", "item": "alma", "to": "papa", "n": 3,
     "then": {"cast": {"papa": {"act": "happy"}}}, "reply": ["Papa odaadja. Az elefánt megeszi az almát."]},
    ask("Hány almát kapott az elefánt?", "Három almát kapott."),
    meet(["orrszarvu", "antilop", "gazella", "strucc"], [P("Nézd, ott még többen vannak!"), "st10_meg_szavanna"]),
    find(["strucc", "gazella", "orrszarvu", "antilop"], "strucc", "Ki szaladt el?", ["st10_strucc_fut"],
         lines=["Hopp! Valaki megijedt, és elszaladt."]),
    rep("st10_strucc_fut"),
    {"t": "step", "lines": [P("A zebra táblája is kopott."), "Írd le neki: zebra!"], "step": {"t": "trace", "word": "zebra"}},
    {"t": "say", "cast": [{"id": "vizilo", "x": 0.4, "sz": 0.8}, {"id": "emma", "x": 0.78}], "props": [],
     "lines": ["Kész a sok tábla. Emma elfáradt.", "st10_viziloval_napozik"]},
    rep("Emma is napozik."),
    {"t": "reward", "lines": ["st10_kaptal_szafari"]},
]},

# 2 ------------------------------------------------------------------ Ki zenél a dzsungelben?
{"id": "ch10_dzsungel", "beats": [
    {"t": "say", "place": "forest", "props": [], "cast": [{"id": "emma", "x": 0.3}, {"id": "cica", "x": 0.7, "act": "scared"}],
     "lines": ["st10_dzsungel", C("Félek! Valaki zenél a fák között."), E("Keressük meg, ki az!")]},
    meet(["oroszlan", "tigris", "leopard", "parduc"], ["Nagy macskák jönnek. Kik ők?"], place="forest"),
    find(["parduc", "leopard", "oroszlan", "tigris"], "tigris", "q_tigris", ["st10_tigris_csikos"],
         lines=[E("Kérdezzük meg a tigrist!")]),
    ask("Melyik állat csíkos?", "st10_tigris_csikos"),
    {"t": "say", "cast": [{"id": "emma", "x": 0.2}, {"id": "cica", "x": 0.45}, {"id": "tigris", "x": 0.78, "sz": 0.8}], "props": [],
     "lines": [E("Tigris, te zenélsz?"), W("tigris", "Nem én. Nézd meg a bokorban!")]},
    {"t": "seek", "place": "forest", "cast": [], "props": [], "lines": ["st10_ki_bujt_el"],
     "spots": [{"pic": "bokor", "x": 0.22, "y": 0.68, "s": 0.3, "hide": "kigyo", "line": "st10_kigyo_bokorban"},
               {"pic": "fa", "x": 0.58, "y": 0.6, "s": 0.32},
               {"pic": "ko", "x": 0.85, "y": 0.8, "s": 0.22, "hide": "gyik", "line": "st10_gyik_kovon"}], "order": ["kigyo", "gyik"]},
    ask("Ki volt a bokorban?", "A kígyó volt ott."),
    {"t": "say", "cast": [{"id": "emma", "x": 0.2}, {"id": "cica", "x": 0.45}, {"id": "kigyo", "x": 0.78}], "props": [],
     "lines": [W("kigyo", "Sssz! Nem mi zenélünk. Nézz fel a fára!")]},
    meet(["majom", "gorilla", "papagaj", "torpepapagaj"], ["st10_fent_a_fan"]),
    {"t": "say", "cast": [{"id": "majom", "x": 0.5, "act": "dance"}, {"id": "cica", "x": 0.85, "sz": 0.6, "act": "happy"}], "props": [],
     "lines": ["st10_majom_gitarozik", C("A majom zenél! Már nem félek.")]},
    ask("Ki zenél a dzsungelben?", "A majom zenél."),
    rep("A majom gitározik."),
    {"t": "step", "lines": [E("Csináljunk plakátot a koncertre!"), "Most írd le: majom!"], "step": {"t": "trace", "word": "majom"}},
    meet(["kameleon", "teknos"], ["Ketten már jönnek is a koncertre. Kik ők?"], reply=["st10_kameleon_szint"]),
    {"t": "step", "lines": [W("tigris", "Én is énekelek! Írj fel engem is!"), "Rakd ki a plakátra: tigris!"],
     "step": {"t": "spell", "words": ["tigris"], "n": 1}},
    {"t": "pet", "cast": [{"id": "emma", "x": 0.2, "act": "dance"}, {"id": "majom", "x": 0.55, "act": "dance"}, {"id": "cica", "x": 0.85, "sz": 0.6, "act": "dance"}],
     "props": [], "lines": ["Vége a koncertnek. Mindenki tapsol."], "prompt": "Simogasd meg a majmot!", "who": "majom", "times": 3,
     "reply": [W("majom", "Köszönöm! Holnap is zenélek.")]},
    rep("Szép volt, majom!"),
    {"t": "reward", "lines": ["st10_kaptal_tollas_csat"]},
]},

# 3 ------------------------------------------------------------------ A hóból a melegbe
{"id": "ch10_hideg", "beats": [
    {"t": "say", "place": "snow", "props": [], "cast": [{"id": "emma", "x": 0.35, "act": "sad"}],
     "lines": ["st10_brr_hideg", E("Minden fehér! Ez itt a hó.")]},
    {"t": "step", "lines": [E("Írok a hóba az ujjammal!")], "step": {"t": "letter", "l": "ó", "word": "ho"}},
    meet(["jegesmedve", "pingvin", "boleny"], ["Valaki jön a hóban. Kik ők?"], place="snow"),
    rep("A jegesmedve a hóban lakik."),
    find(["boleny", "pingvin", "jegesmedve"], "pingvin", "q_pingvin", ["st10_pingvin_fejest_ugrik"],
         lines=[E("Fázom! Ki tud úszni a hideg vízben?"), "A pingvin tud."]),
    ask("Mit csinál a pingvin?", "Fejest ugrik a vízbe."),
    {"t": "say", "cast": [{"id": "emma", "x": 0.3, "act": "sad"}, {"id": "pingvin", "x": 0.7}], "props": [],
     "lines": [W("pingvin", "Fázol, Emma? Menj a meleg állatkertbe!")]},
    {"t": "say", "place": "zoo", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}],
     "lines": ["st10_most_meleg", "Jaj! Tanyasi állatok is beszöktek ide.", E("Ki hol lakik? Vigyük haza őket!")]},
    {"t": "sort", "bins": [{"world": "vadon", "icon": "oroszlan", "items": ["pingvin", "kenguru", "panda"]},
                           {"world": "tanya", "icon": "tehen", "items": ["csibe", "lo", "nyul"]}]},
    ask("Hol lakik a ló?", "A ló a tanyán lakik."),
    {"t": "step", "lines": ["A ló hazament. Írjuk ki az istállójára: ló!"], "step": {"t": "spell", "words": ["lo"], "n": 1}},
    meet(["kenguru", "koala", "panda", "teve"], ["Kik maradtak az állatkertben?", "st10_messzi"], place="zoo"),
    find(["koala", "teve", "panda", "kenguru"], "kenguru", "Ki ugrott nagyot?", ["st10_kenguru_ugrik"],
         lines=["Hopp! Valaki átugrotta a kerítést."]),
    ask("Mit csinál a kenguru?", "st10_kenguru_ugrik"),
    meet(["pup"], [E("És mi van a teve hátán?")], reply=["st10_teve_pup"]),
    rep("st10_teve_pup"),
    {"t": "step", "lines": [E("Lerajzolom a tevét a pingvinnek."), "Írd alá: teve!"], "step": {"t": "trace", "word": "teve"}},
    rep("Szia, pingvin! Itt meleg van."),
    {"t": "reward", "lines": ["st10_kaptal_fulvedo"]},
]},

# 4 ------------------------------------------------------------------ Kié a méz?
{"id": "ch10_erdei", "beats": [
    {"t": "say", "place": "forest", "props": [], "cast": [{"id": "emma", "x": 0.25}, {"id": "mez", "x": 0.5, "sz": 0.35}, {"id": "papa", "x": 0.75}],
     "lines": [E("Nézd, papa! Egy üveg méz a fűben."), P("Valaki elvesztette. Keressük meg, kié!")]},
    meet(["medve", "mosomedve", "farkas", "roka"], ["st10_erdei_allatok"], place="forest"),
    {"t": "say", "cast": [{"id": "emma", "x": 0.25}, {"id": "roka", "x": 0.7}], "props": [],
     "lines": [E("Róka, tiéd a méz?"), W("roka", "Nem az enyém. Én nem szeretem a mézet.")]},
    ask("Szereti a róka a mézet?", "Nem, nem szereti."),
    {"t": "seek", "place": "forest", "cast": [], "props": [], "lines": ["A kicsik elbújtak. Őket is megkérdezzük.", "st10_keresd_erdo"],
     "spots": [{"pic": "fa", "x": 0.22, "y": 0.6, "s": 0.32, "hide": "mokus", "line": "st10_mokus_fan"},
               {"pic": "falevel", "x": 0.55, "y": 0.8, "s": 0.24, "hide": "sun", "line": "st10_sun_levelek"},
               {"pic": "fold", "x": 0.84, "y": 0.8, "s": 0.24, "hide": "vakond", "line": "st10_vakond_foldben"}],
     "order": ["mokus", "sun", "vakond"]},
    ask("Hol lakik a mókus?", "st10_mokus_fan"),
    rep("st10_vakond_foldben"),
    {"t": "say", "cast": [{"id": "emma", "x": 0.25}, {"id": "mokus", "x": 0.7}], "props": [],
     "lines": [W("mokus", "Nem a miénk. Én a makkot szeretem.")]},
    meet(["szarvas", "oz", "vaddiszno", "borz"], [P("Nézd, kik jönnek még!"), "st10_meg_erdei"]),
    find(["roka", "farkas", "medve", "oz"], "medve", "st10_ki_szereti_a_mezet", ["st10_medve_mez"],
         lines=["Ők sem kérnek mézet.", "Valaki brummog a fák között."]),
    ask("Mit szeret a medve?", "A medve a mézet szereti."),
    {"t": "say", "cast": [{"id": "emma", "x": 0.25}, {"id": "medve", "x": 0.7, "sz": 0.8, "act": "happy"}], "props": [],
     "lines": [W("medve", "Brumm! Ez az én mézem. Köszönöm!"), E("Írjuk rá, hogy többé ne vesszen el!")]},
    {"t": "step", "lines": ["Mi van az üvegben? Most írd le: méz!"], "step": {"t": "trace", "word": "mez"}},
    {"t": "step", "lines": ["És kié a méz? Rakd ki: medve!"], "step": {"t": "spell", "words": ["medve"], "n": 1}},
    meet(["vakondok", "kolyok"], [W("medve", "Gyertek, kicsik! Jut nektek is.")], reply=["st10_kicsinyek"]),
    rep("st10_medve_mez"),
    rep("Jó étvágyat, medve!"),
    {"t": "reward", "lines": ["st10_kaptal_erdei_ruha"]},
]},

# 5 ------------------------------------------------------------------ Kié a három tojás?
{"id": "ch10_madarak", "beats": [
    {"t": "say", "place": "park", "night": False, "props": [], "cast": [{"id": "emma", "x": 0.35, "act": "happy"}],
     "lines": ["st10_etessuk_madarakat"]},
    {"t": "drag", "lines": ["Mit esznek a madarak?"], "prompt": "Add oda Emmának!", "items": ["ko", "kenyer", "labda"], "answer": "kenyer", "to": "emma",
     "then": {"cast": {"emma": {"act": "happy"}}}, "reply": ["Emma morzsát szór. Jönnek a madarak!"]},
    ask("Mit esznek a madarak?", "A madarak kenyeret esznek."),
    meet(["galamb", "vereb", "rigo", "feketerigo"], ["Kik jöttek enni?"], reply=["st10_varosi_madarak"], place="park"),
    meet(["madar", "szarny", "csor"], [E("Nézd, egy kismadár! Mije van neki?")]),
    rep("A madárnak szárnya és csőre van."),
    {"t": "say", "cast": [{"id": "emma", "x": 0.25, "act": "sad"}, {"id": "tojas", "x": 0.65, "sz": 0.35}], "props": [],
     "lines": ["Jaj! Tojások vannak a fűben.", "Kiestek egy fészekből."]},
    {"t": "count", "cast": [{"id": "emma", "x": 0.3}], "lines": [E("Összeszedem őket. Hány tojás van?")], "prompt": "Adj Emmának három tojást!",
     "item": "tojas", "to": "emma", "n": 3, "then": {"cast": {"emma": {"act": "happy"}}}, "reply": [E("Megvan mind a három!")]},
    ask("Hány tojást talált Emma?", "Három tojást talált."),
    meet(["fecske", "golya", "siraly", "sas"], ["Nagy madarak repülnek ide.", "st10_meg_madarak"]),
    find(["sas", "golya", "fecske", "siraly"], "golya", "Kinek van hosszú lába?", ["st10_golya_hosszu_laba", W("golya", "Az én tojásaim! Köszönöm, Emma!")],
         lines=["Az egyik madár a tojásait keresi.", "Hosszú lába van."]),
    rep("st10_golya_hosszu_laba"),
    {"t": "step", "lines": ["Írjuk rá a fészekre, hogy kié!", "Rakd ki: gólya!"], "step": {"t": "spell", "words": ["golya"], "n": 1}},
    meet(["flamingo"], ["A gólya barátja is eljött. Ki ő?"], reply=["st10_flamingo"]),
    {"t": "say", "night": True, "cast": [{"id": "bagoly", "x": 0.35, "sz": 0.6}, {"id": "denever", "x": 0.72, "sz": 0.5, "dy": -0.2}], "props": [],
     "lines": ["Este lett. A gólya alszik a fészkében.", "st10_ejjel_ebren", "st10_ejszakai_madarak"]},
    ask("st10_ki_ebren_ejjel", "A bagoly van ébren."),
    {"t": "step", "lines": [E("Lerajzolom a baglyot mamának."), "Írd alá: bagoly!"], "step": {"t": "trace", "word": "bagoly"}},
    rep("Jó éjszakát, madarak!"),
    {"t": "reward", "lines": ["st10_kaptal_tollas_kalap"]},
]},

# 6 ------------------------------------------------------------------ A széttépett cirkuszjegy
{"id": "ch10_cirkusz", "beats": [
    {"t": "say", "place": "circus", "night": False, "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "mama", "x": 0.7}],
     "lines": ["st10_cirkuszba", M("Itt a jegyünk, Emma!")]},
    {"t": "say", "cast": [{"id": "emma", "x": 0.2, "act": "sad"}, {"id": "mama", "x": 0.5}, {"id": "kutya", "x": 0.8, "act": "run"}],
     "lines": ["Jaj! Egy kutya elkapta a jegyet.", "A jegy elszakadt.", M("Semmi baj. Rakjuk össze!")]},
    {"t": "puzzle", "pic": "pz_ch10_cirkusz", "name": "cirkusz"},
    rep("st10_cirkuszba"),
    {"t": "meet", "props": [], "cast": [{"id": "cirkusz", "x": 0.5, "sz": 0.56}], "lines": ["Kész a jegy. Bemehetünk a sátorba!"],
     "prompt": "Érintsd meg a cirkuszt!", "who": ["cirkusz"], "reply": ["st10_kezdodik"]},
    {"t": "say", "cast": [{"id": "oroszlan", "x": 0.35, "act": "angry"}, {"id": "kolyok", "x": 0.72, "sz": 0.45}], "props": [],
     "lines": ["st10_oroszlan_bog", "st10_kolyok"]},
    ask("Mit csinál az oroszlán?", "Az oroszlán bőg."),
    {"t": "pet", "props": [], "cast": [{"id": "kutya", "x": 0.5, "act": "happy"}], "lines": ["Most az a kutya jön, aki elkapta a jegyet!", "st10_kutya_ugrik"],
     "prompt": "st10_erintsd_kutyat", "who": "kutya", "times": 3, "reply": ["st10_csovalja"]},
    rep("st10_csovalja"),
    {"t": "say", "props": [], "cast": [{"id": "foka", "x": 0.5, "act": "happy"}], "lines": ["Az utolsó szám következik.", "st10_foka_fejest"]},
    ask("Ki labdázik?", "st10_foka_fejest"),
    {"t": "meet", "props": [], "cast": [{"id": "emma", "x": 0.2}, {"id": "mama", "x": 0.5}, {"id": "foka", "x": 0.8}], "lines": ["Vége az előadásnak.", "st10_bravo"],
     "prompt": "st_erintsd_meg", "who": ["emma", "mama"], "act": "happy"},
    {"t": "say", "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "mama", "x": 0.7}], "props": [],
     "lines": [M("Ki tetszett a legjobban?"), E("A fóka! Írok neki levelet.")]},
    {"t": "step", "lines": ["Kinek szól a levél? Rakd ki: fóka!"], "step": {"t": "spell", "words": ["foka"], "n": 1}},
    {"t": "step", "lines": ["És ki írta? Írd alá: Emma!"], "step": {"t": "trace", "word": "emma"}},
    rep("Ügyes voltál, fóka!"),
    ask("Hol voltunk ma?", "Cirkuszban voltunk."),
    {"t": "reward", "lines": ["st10_kaptal_cirkuszi_ruha"]},
]},

# 7 ------------------------------------------------------------------ Állatos könyv mamának
{"id": "ch10_emlekszel", "beats": [
    {"t": "say", "place": "zoo", "night": False, "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "cica", "x": 0.7}],
     "lines": ["st10_emlekszel", E("Csinálunk mamának egy állatos könyvet!")]},
    find(["vizilo", "zsiraf", "elefant"], "zsiraf", "st10_ki_a_legmagasabb", ["st10_zsiraf_magas"],
         lines=[E("Az első oldalra a legmagasabb kerül.")], place="zoo"),
    {"t": "step", "lines": ["Írjuk a képe alá a nevét!", "Rakd ki: zsiráf!"], "step": {"t": "spell", "words": ["zsiraf"], "n": 1}},
    find(["teknos", "kigyo", "majom"], "kigyo", "st10_ki_bujt_a_bokorban", ["st10_kigyo_bokorban"],
         lines=[C("A dzsungelben valaki megijesztett engem.")], place="forest"),
    rep("st10_kigyo_bokorban"),
    find(["teve", "panda", "koala"], "teve", "st10_kinek_van_pupja", ["st10_teve_pup"],
         lines=[E("A kígyó is bekerül. Ki legyen a következő?")], place="zoo"),
    ask("st10_kinek_van_pupja", "A tevének van púpja."),
    {"t": "step", "lines": ["A teve képe is kész. Írd alá: teve!"], "step": {"t": "trace", "word": "teve"}},
    {"t": "say", "cast": [{"id": "emma", "x": 0.3}, {"id": "cica", "x": 0.7, "act": "sad"}], "props": [],
     "lines": [C("Én is benne leszek a könyvben?"), E("Te nem a vadonban laksz! Nézzük, ki hol lakik!")]},
    {"t": "sort", "bins": [{"world": "vadon", "icon": "oroszlan", "items": ["vizilo", "zsiraf", "elefant"]},
                           {"world": "tanya", "icon": "tehen", "items": ["kecske", "szamar", "cica"]}]},
    ask("Hol lakik a kecske?", "A kecske a tanyán lakik."),
    find(["sun", "mokus", "vakond"], "mokus", "st10_ki_lakik_fan", ["st10_mokus_fan"],
         lines=[E("Most az erdő jön a könyvben.")], place="forest"),
    rep("st10_mokus_fan"),
    find(["bagoly", "galamb", "golya"], "bagoly", "st10_ki_ebren_ejjel", ["st10_ejjel_ebren"],
         lines=["Az utolsó oldalon már este van."], place="park", night=True),
    ask("st10_ki_ebren_ejjel", "A bagoly van ébren."),
    {"t": "say", "place": "zoo", "night": False, "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "cica", "x": 0.7, "act": "happy"}], "props": [],
     "lines": [E("Kész a könyv! A borítóra a kedvencem kerül.")]},
    {"t": "step", "lines": ["Emma kedvence a fóka. Rakd ki: fóka!"], "step": {"t": "spell", "words": ["foka"], "n": 1}},
    rep("Kész az állatos könyv!"),
    {"t": "reward", "lines": ["st10_kaptal_cirkuszi_kalap"]},
]},
]
