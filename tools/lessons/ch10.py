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


def find(ids, answer, prompt, reply, lines=(), **kw):
    return {"t": "find", "props": [], "cast": row(*ids), "lines": list(lines), "prompt": prompt, "answer": answer,
            "among": [i for i in ids if i != answer], "reply": reply, **kw}


LESSONS = [
# 1 ------------------------------------------------------------------ A zsiráf névtáblája
# Goal: somebody is crying at the zoo gate (the giraffe lost its name tag); Emma writes new tags until nobody is sad.
{"id": "ch10_szavanna", "beats": [
    {"t": "say", "place": "zoo", "props": [], "cast": [{"id": "emma", "x": 0.3}, {"id": "papa", "x": 0.7}],
     "lines": [P("st10_allatkert"), "A kapuban valaki sír.", E("Ki sír itt, papa?")]},
    find(["zebra", "elefant", "vizilo", "zsiraf"], "zsiraf", "st10_ki_a_legmagasabb", ["st10_zsiraf_magas"],
         lines=["Magasról potyognak a könnyek."]),
    ask("Milyen a zsiráf?", "st10_zsiraf_magas"),
    {"t": "say", "cast": [{"id": "emma", "x": 0.25}, {"id": "zsiraf", "x": 0.68, "sz": 0.8, "act": "sad"}], "props": [],
     "lines": ["A zsiráf szomorú. Leesett a névtáblája.", E("Ne sírj, zsiráf! Írok neked újat.")]},
    {"t": "step", "lines": ["Milyen betűvel kezdődik a neve?"], "step": {"t": "letter", "l": "zs", "word": "zsiraf"}},
    {"t": "step", "lines": ["Most rakd ki a táblára: zsiráf!"], "step": {"t": "spell", "words": ["zsiraf"], "n": 1}},
    {"t": "say", "cast": [{"id": "emma", "x": 0.25, "act": "happy"}, {"id": "zsiraf", "x": 0.68, "sz": 0.8, "act": "happy"}],
     "lines": [W("zsiraf", "Köszönöm, Emma! Megvan a nevem."), E("De ki teszi fel a táblát a magas fára?")]},
    {"t": "say", "cast": [{"id": "emma", "x": 0.25}, {"id": "elefant", "x": 0.7, "sz": 0.8, "act": "happy"}], "props": [],
     "lines": ["st10_elefant_orranya", W("elefant", "Majd én felteszem az ormányommal!")]},
    ask("Mije van az elefántnak?", "Hosszú ormánya van."),
    rep("A zsiráf örül a táblának."),
    {"t": "count", "cast": [{"id": "papa", "x": 0.25}, {"id": "elefant", "x": 0.72, "sz": 0.8}], "props": [],
     "lines": [P("Az elefánt éhes. Három almát kér.")], "prompt": "Adj papának három almát!", "item": "alma", "to": "papa", "n": 3,
     "then": {"cast": {"papa": {"act": "happy"}}}, "reply": ["Papa odaadja. Az elefánt megeszi az almát."]},
    ask("Hány almát kapott az elefánt?", "Három almát kapott."),
    find(["strucc", "gazella", "orrszarvu", "antilop"], "strucc", "Ki szaladt el?", ["st10_strucc_fut"],
         lines=["A többiek is táblát kérnek. Sorba állnak.", "Hopp! Valaki megijedt, és elszaladt."]),
    rep("st10_strucc_fut"),
    {"t": "step", "lines": [P("A zebra táblája is kopott."), "Írd le neki: zebra!"], "step": {"t": "trace", "word": "zebra"}},
    {"t": "say", "cast": [{"id": "vizilo", "x": 0.4, "sz": 0.8}, {"id": "emma", "x": 0.78}], "props": [],
     "lines": ["Kész a sok tábla. Már senki sem sír.", "st10_viziloval_napozik"]},
    rep("Emma is napozik."),
    {"t": "reward", "lines": ["st10_kaptal_szafari"]},
]},

# 2 ------------------------------------------------------------------ Ki zenél a dzsungelben?
# Goal: the cat is scared because somebody is playing music in the jungle; Emma asks her way to the musician.
{"id": "ch10_dzsungel", "beats": [
    {"t": "say", "place": "forest", "props": [], "cast": [{"id": "emma", "x": 0.3}, {"id": "cica", "x": 0.7, "act": "scared"}],
     "lines": ["st10_dzsungel", C("Félek! Valaki zenél a fák között."), E("Keressük meg, ki az!")]},
    find(["parduc", "leopard", "oroszlan", "tigris"], "tigris", "q_tigris", ["st10_tigris_csikos"],
         lines=["Jön az oroszlán, a leopárd, a párduc és a tigris.", E("Kérdezzük meg a tigrist!")], place="forest"),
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
    {"t": "say", "cast": [{"id": "gorilla", "x": 0.14, "sz": 0.56}, {"id": "papagaj", "x": 0.38, "sz": 0.5}, {"id": "majom", "x": 0.63, "act": "dance"},
                          {"id": "cica", "x": 0.87, "sz": 0.6, "act": "happy"}], "props": [],
     "lines": ["st10_fent_a_fan", W("gorilla", "Én nem zenélek. Én alszom."), W("papagaj", "Én csak csivitelek. Ott a zenész!"),
               "st10_majom_gitarozik", C("A majom zenél! Már nem félek.")]},
    ask("Ki zenél a dzsungelben?", "A majom zenél."),
    rep("A majom gitározik."),
    {"t": "step", "lines": [E("Csináljunk plakátot a koncertre!"), "Most írd le: majom!"], "step": {"t": "trace", "word": "majom"}},
    {"t": "say", "cast": [{"id": "kameleon", "x": 0.3, "sz": 0.56}, {"id": "teknos", "x": 0.7, "sz": 0.56}], "props": [],
     "lines": ["Ketten már jönnek is a koncertre.", "st10_kameleon_szint"]},
    {"t": "step", "lines": [W("tigris", "Én is énekelek! Írj fel engem is!"), "Rakd ki a plakátra: tigris!"],
     "step": {"t": "spell", "words": ["tigris"], "n": 1}},
    {"t": "pet", "cast": [{"id": "emma", "x": 0.2, "act": "dance"}, {"id": "majom", "x": 0.55, "act": "dance"}, {"id": "cica", "x": 0.85, "sz": 0.6, "act": "dance"}],
     "props": [], "lines": ["Vége a koncertnek. Mindenki tapsol."], "prompt": "Simogasd meg a majmot!", "who": "majom", "times": 3,
     "reply": [W("majom", "Köszönöm! Holnap is zenélek.")]},
    rep("Szép volt, majom!"),
    {"t": "reward", "lines": ["st10_kaptal_tollas_csat"]},
]},

# 3 ------------------------------------------------------------------ A hóból a melegbe
# Goal: Emma is freezing in the snow; the penguin sends her to the warm zoo, and she sends him a drawing from there.
{"id": "ch10_hideg", "beats": [
    {"t": "say", "place": "snow", "props": [], "cast": [{"id": "emma", "x": 0.35, "act": "sad"}],
     "lines": ["st10_brr_hideg", E("Minden fehér! Ez itt a hó.")]},
    {"t": "step", "lines": [E("Írok a hóba az ujjammal!")], "step": {"t": "letter", "l": "ó", "word": "ho"}},
    {"t": "say", "place": "snow", "props": [], "cast": [{"id": "emma", "x": 0.2, "act": "sad"}, {"id": "jegesmedve", "x": 0.52, "sz": 0.7}, {"id": "boleny", "x": 0.83, "sz": 0.7}],
     "lines": ["Valaki jön a hóban.", W("jegesmedve", "Én jegesmedve vagyok. Itt lakom a hóban."), W("boleny", "Én bölény vagyok. Meleg a bundám.")]},
    rep("A jegesmedve a hóban lakik."),
    find(["boleny", "pingvin", "jegesmedve"], "pingvin", "q_pingvin", ["st10_pingvin_fejest_ugrik"],
         lines=[E("Én fázom! Ki tudja, hol van meleg?"), "A pingvin integet a víz mellől."]),
    ask("Mit csinál a pingvin?", "Fejest ugrik a vízbe."),
    {"t": "say", "cast": [{"id": "emma", "x": 0.3, "act": "sad"}, {"id": "pingvin", "x": 0.7}], "props": [],
     "lines": [W("pingvin", "Fázol, Emma? Menj a meleg állatkertbe!"), E("Köszönöm! Majd rajzolok neked onnan.")]},
    find(["koala", "teve", "panda", "kenguru"], "kenguru", "Ki ugrott nagyot?", ["st10_kenguru_ugrik"],
         lines=["st10_most_meleg", "st10_messzi", "Hopp! Valaki átugrotta a kerítést."], place="zoo"),
    ask("Mit csinál a kenguru?", "st10_kenguru_ugrik"),
    {"t": "say", "place": "zoo", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "sad"}],
     "lines": ["A kerítés kidőlt.", "Jaj! Tanyasi állatok is beszöktek ide.", E("Ki hol lakik? Vigyük haza őket!")]},
    {"t": "sort", "bins": [{"world": "vadon", "icon": "oroszlan", "items": ["pingvin", "kenguru", "panda"]},
                           {"world": "tanya", "icon": "tehen", "items": ["csibe", "lo", "nyul"]}]},
    ask("Hol lakik a ló?", "A ló a tanyán lakik."),
    {"t": "step", "lines": ["A ló hazament. Írjuk ki az istállójára: ló!"], "step": {"t": "spell", "words": ["lo"], "n": 1}},
    {"t": "say", "cast": [{"id": "emma", "x": 0.25, "act": "happy"}, {"id": "teve", "x": 0.68, "sz": 0.8}], "props": [],
     "lines": ["Megint rend van az állatkertben.", W("teve", "Köszönöm, Emma! Ülj fel a púpomra!")]},
    ask("Mije van a tevének?", "st10_teve_pup"),
    {"t": "step", "lines": [E("Lerajzolom a tevét a pingvinnek."), "Írd alá: teve!"], "step": {"t": "trace", "word": "teve"}},
    rep("Szia, pingvin! Itt meleg van."),
    {"t": "reward", "lines": ["st10_kaptal_fulvedo"]},
]},

# 4 ------------------------------------------------------------------ Kié a méz?
# Goal: Emma and papa find a lost jar of honey and ask the forest animals one by one until they find its owner.
{"id": "ch10_erdei", "beats": [
    {"t": "say", "place": "forest", "props": [], "cast": [{"id": "emma", "x": 0.25}, {"id": "mez", "x": 0.5, "sz": 0.35}, {"id": "papa", "x": 0.75}],
     "lines": [E("Nézd, papa! Egy üveg méz a fűben."), P("Valaki elvesztette. Keressük meg, kié!")]},
    {"t": "say", "cast": [{"id": "emma", "x": 0.14}, {"id": "mosomedve", "x": 0.4, "sz": 0.56}, {"id": "farkas", "x": 0.64, "sz": 0.56}, {"id": "roka", "x": 0.87, "sz": 0.56}], "props": [],
     "lines": [W("mosomedve", "Én mosómedve vagyok. Nem az enyém."), W("farkas", "Én farkas vagyok. Az enyém sem."),
               E("Róka, tiéd a méz?"), W("roka", "Nem az enyém. Én nem szeretem a mézet.")]},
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
    {"t": "say", "cast": row("szarvas", "oz", "vaddiszno", "borz"), "props": [],
     "lines": [P("Nézd, kik jönnek még!"), "A szarvas, az őz, a vaddisznó és a borz.", "Ők sem kérnek mézet."]},
    find(["roka", "farkas", "medve", "oz"], "medve", "st10_ki_szereti_a_mezet", ["st10_medve_mez"],
         lines=["Valaki brummog a fák között."]),
    ask("Mit szeret a medve?", "A medve a mézet szereti."),
    {"t": "say", "cast": [{"id": "emma", "x": 0.25}, {"id": "medve", "x": 0.7, "sz": 0.8, "act": "happy"}], "props": [],
     "lines": [W("medve", "Brumm! Ez az én mézem. Köszönöm!"), E("Írjuk rá, hogy többé ne vesszen el!")]},
    {"t": "step", "lines": ["Mi van az üvegben? Most írd le: méz!"], "step": {"t": "trace", "word": "mez"}},
    {"t": "step", "lines": ["És kié a méz? Rakd ki: medve!"], "step": {"t": "spell", "words": ["medve"], "n": 1}},
    {"t": "say", "cast": [{"id": "medve", "x": 0.25, "sz": 0.8, "act": "happy"}, {"id": "vakondok", "x": 0.6, "sz": 0.5}, {"id": "kolyok", "x": 0.85, "sz": 0.5}], "props": [],
     "lines": [W("medve", "Gyertek, kicsik! Jut nektek is."), "st10_kicsinyek"]},
    rep("st10_medve_mez"),
    rep("Jó étvágyat, medve!"),
    {"t": "reward", "lines": ["st10_kaptal_erdei_ruha"]},
]},

# 5 ------------------------------------------------------------------ Kié a három tojás?
# Goal: while feeding the birds a little bird shows Emma three eggs fallen from a nest; she finds their mother,
# and when the mother gets sleepy at night the owl and the bat take over guarding the eggs.
{"id": "ch10_madarak", "beats": [
    {"t": "say", "place": "park", "night": False, "props": [], "cast": [{"id": "emma", "x": 0.35, "act": "happy"}],
     "lines": ["st10_etessuk_madarakat"]},
    {"t": "drag", "lines": ["Mit esznek a madarak?"], "prompt": "Add oda Emmának!", "items": ["ko", "kenyer", "labda"], "answer": "kenyer", "to": "emma",
     "then": {"cast": {"emma": {"act": "happy"}}}, "reply": ["Emma morzsát szór. Jönnek a madarak!"]},
    ask("Mit esznek a madarak?", "A madarak kenyeret esznek."),
    {"t": "say", "place": "park", "cast": row("galamb", "vereb", "rigo", "madar"), "props": [],
     "lines": ["Eszik a galamb, a veréb és a rigó.", "st10_varosi_madarak", "De egy kismadár nem eszik.",
               "Csapkod a szárnyával, és a csőrével mutat valamit."]},
    rep("A madárnak szárnya és csőre van."),
    {"t": "say", "cast": [{"id": "emma", "x": 0.25, "act": "sad"}, {"id": "tojas", "x": 0.65, "sz": 0.35}], "props": [],
     "lines": ["Jaj! Tojások vannak a fűben.", "Kiestek egy fészekből."]},
    {"t": "count", "cast": [{"id": "emma", "x": 0.3}], "lines": [E("Összeszedem őket. Hány tojás van?")], "prompt": "Adj Emmának három tojást!",
     "item": "tojas", "to": "emma", "n": 3, "then": {"cast": {"emma": {"act": "happy"}}}, "reply": [E("Megvan mind a három!")]},
    ask("Hány tojást talált Emma?", "Három tojást talált."),
    find(["sas", "golya", "fecske", "siraly"], "golya", "Kinek van hosszú lába?", ["st10_golya_hosszu_laba", W("golya", "Az én tojásaim! Köszönöm, Emma!")],
         lines=["Jön a fecske, a gólya, a sirály és a sas.", "Az egyik madár a tojásait keresi.", "Hosszú lába van."]),
    rep("st10_golya_hosszu_laba"),
    {"t": "step", "lines": ["Írjuk rá a fészekre, hogy kié!", "Rakd ki: gólya!"], "step": {"t": "spell", "words": ["golya"], "n": 1}},
    {"t": "say", "cast": [{"id": "golya", "x": 0.3, "sz": 0.6, "act": "happy"}, {"id": "flamingo", "x": 0.7, "sz": 0.6}], "props": [],
     "lines": ["A gólya barátja is eljött megnézni a tojásokat.", "st10_flamingo"]},
    {"t": "say", "night": True, "cast": [{"id": "golya", "x": 0.2, "sz": 0.6}, {"id": "bagoly", "x": 0.55, "sz": 0.6}, {"id": "denever", "x": 0.85, "sz": 0.5, "dy": -0.2}], "props": [],
     "lines": ["Este lett. A gólya nagyon álmos.", W("golya", "De ki vigyáz éjjel a tojásaimra?"), "st10_ejjel_ebren"]},
    ask("st10_ki_ebren_ejjel", "A bagoly van ébren."),
    {"t": "say", "cast": [{"id": "golya", "x": 0.2, "sz": 0.6, "act": "sleep"}, {"id": "bagoly", "x": 0.55, "sz": 0.6}, {"id": "denever", "x": 0.85, "sz": 0.5, "dy": -0.2}],
     "lines": ["st10_ejszakai_madarak", W("bagoly", "Huhú! Aludj csak, gólya! Mi vigyázunk a tojásokra.")]},
    {"t": "step", "lines": ["A fészekre azt is kiírjuk, ki vigyáz rá éjjel.", "Írd alá: bagoly!"], "step": {"t": "trace", "word": "bagoly"}},
    rep("Jó éjszakát, madarak!"),
    {"t": "reward", "lines": ["st10_kaptal_tollas_kalap"]},
]},

# 6 ------------------------------------------------------------------ A széttépett cirkuszjegy
# Goal: a dog tears the circus ticket; Emma mends it, gets in, sees the show (the same dog performs) and thanks her favourite.
{"id": "ch10_cirkusz", "beats": [
    {"t": "say", "place": "circus", "night": False, "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "mama", "x": 0.7}],
     "lines": ["st10_cirkuszba", M("Itt a jegyünk, Emma!")]},
    {"t": "say", "cast": [{"id": "emma", "x": 0.2, "act": "sad"}, {"id": "mama", "x": 0.5}, {"id": "kutya", "x": 0.8, "act": "run"}],
     "lines": ["Jaj! Egy kutya elkapta a jegyet.", "A jegy elszakadt.", M("Semmi baj. Rakjuk össze!")]},
    {"t": "puzzle", "pic": "pz_ch10_cirkusz", "name": "cirkusz"},
    rep("st10_cirkuszba"),
    {"t": "pet", "props": [], "cast": [{"id": "cirkusz", "x": 0.5, "sz": 0.56}], "lines": ["Kész a jegy. Bemehetünk a sátorba!"],
     "prompt": "Érintsd meg a cirkuszt!", "who": "cirkusz", "times": 1, "reply": ["st10_kezdodik"]},
    {"t": "say", "cast": [{"id": "oroszlan", "x": 0.35, "act": "angry"}, {"id": "kolyok", "x": 0.72, "sz": 0.45}], "props": [],
     "lines": ["st10_oroszlan_bog", "st10_kolyok"]},
    ask("Mit csinál az oroszlán?", "Az oroszlán bőg."),
    {"t": "pet", "props": [], "cast": [{"id": "mama", "x": 0.2}, {"id": "kutya", "x": 0.6, "act": "happy"}],
     "lines": ["Most az a kutya jön, aki elkapta a jegyet!", "st10_kutya_ugrik", M("Nem haragszunk rá. Simogasd meg!")],
     "prompt": "st10_erintsd_kutyat", "who": "kutya", "times": 3, "reply": ["st10_csovalja"]},
    rep("st10_csovalja"),
    {"t": "say", "props": [], "cast": [{"id": "foka", "x": 0.5, "act": "happy"}], "lines": ["Az utolsó szám következik.", "st10_foka_fejest"]},
    ask("Ki labdázik?", "st10_foka_fejest"),
    {"t": "repeat", "cast": [{"id": "emma", "x": 0.2, "act": "happy"}, {"id": "mama", "x": 0.5, "act": "happy"}, {"id": "foka", "x": 0.8}],
     "lines": ["Vége az előadásnak.", "mondd", "st10_bravo"], "clip": "st10_bravo"},
    {"t": "say", "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "mama", "x": 0.7}], "props": [],
     "lines": [M("Ki tetszett a legjobban?"), E("A fóka! Írok neki levelet.")]},
    {"t": "step", "lines": ["Kinek szól a levél? Rakd ki: fóka!"], "step": {"t": "spell", "words": ["foka"], "n": 1}},
    {"t": "step", "lines": ["És ki írta? Írd alá: Emma!"], "step": {"t": "trace", "word": "emma"}},
    rep("Ügyes voltál, fóka!"),
    ask("Hol voltunk ma?", "Cirkuszban voltunk."),
    {"t": "reward", "lines": ["st10_kaptal_cirkuszi_ruha"]},
]},

# 7 ------------------------------------------------------------------ Állatos könyv mamának
# Goal: the wind blows Emma's hat away at the zoo; each animal she remembers passes her on until the owl brings it back at night.
{"id": "ch10_emlekszel", "beats": [
    {"t": "say", "place": "zoo", "night": False, "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "sad"}, {"id": "cica", "x": 0.7}],
     "lines": ["st10_emlekszel", "Hopp! A szél lefújta Emma kalapját.", E("Jaj, a kalapom! Fent van a magas fán.")]},
    find(["vizilo", "zsiraf", "elefant"], "zsiraf", "st10_ki_a_legmagasabb", ["st10_zsiraf_magas"],
         lines=[E("Ki éri el? Nagyon magas állat kell ide.")], place="zoo"),
    ask("Milyen a zsiráf?", "st10_zsiraf_magas"),
    {"t": "say", "cast": [{"id": "emma", "x": 0.25}, {"id": "zsiraf", "x": 0.68, "sz": 0.8}], "props": [],
     "lines": [W("zsiraf", "Segítek, Emma! Nyújtom a nyakam."), "De megint fúj a szél. A kalap a bokrok közé esik."]},
    {"t": "seek", "place": "zoo", "cast": [], "props": [], "lines": ["Hová esett a kalap? Nézz be mindenhová!"],
     "spots": [{"pic": "bokor", "x": 0.22, "y": 0.68, "s": 0.3, "hide": "kigyo", "line": "st10_kigyo_bokorban"},
               {"pic": "fa", "x": 0.58, "y": 0.6, "s": 0.32},
               {"pic": "ko", "x": 0.85, "y": 0.8, "s": 0.22, "hide": "gyik", "line": "st10_gyik_kovon"}], "order": ["kigyo", "gyik"]},
    rep("st10_kigyo_bokorban", cast=[{"id": "emma", "x": 0.25}, {"id": "kigyo", "x": 0.7}]),
    {"t": "say", "lines": [E("Kígyó, nem láttad a kalapomat?"), W("kigyo", "Sssz! Ráesett valakinek a púpjára. Ő meg továbbment.")]},
    find(["teve", "panda", "koala"], "teve", "st10_kinek_van_pupja", ["st10_teve_pup"],
         lines=[E("Kinek a púpján lehet a kalapom?")]),
    ask("st10_kinek_van_pupja", "A tevének van púpja."),
    {"t": "say", "cast": [{"id": "emma", "x": 0.2, "act": "sad"}, {"id": "teve", "x": 0.52, "sz": 0.8}, {"id": "mokus", "x": 0.85, "sz": 0.5}], "props": [],
     "lines": [W("teve", "A púpomon volt, de egy mókus felvitte a fára."), "st10_mokus_fan"]},
    rep("st10_mokus_fan"),
    {"t": "say", "night": True, "cast": [{"id": "emma", "x": 0.3, "act": "sad"}, {"id": "cica", "x": 0.7}], "props": [],
     "lines": ["Mire a fához érnek, este lesz. A mókus már alszik.", E("Sötét van. Ki tud most felrepülni a kalapért?")]},
    find(["bagoly", "galamb", "golya"], "bagoly", "st10_ki_ebren_ejjel", ["st10_ejjel_ebren"]),
    ask("st10_ki_ebren_ejjel", "A bagoly van ébren."),
    {"t": "say", "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "bagoly", "x": 0.7, "sz": 0.6}], "props": [],
     "lines": [W("bagoly", "Huhú! Lehozom neked a kalapot."), E("Megvan a kalapom! Köszönöm, bagoly!")]},
    rep("st10_bravo"),
    {"t": "step", "lines": [E("Beleírom a nevemet, hogy többé ne vesszen el."), "Írd bele: Emma!"], "step": {"t": "trace", "word": "emma"}},
    {"t": "step", "lines": ["Emma köszönő lapot ír a segítőinek.", "Rakd ki: zsiráf!"], "step": {"t": "spell", "words": ["zsiraf"], "n": 1}},
    {"t": "step", "lines": ["A tevének is ír egyet. Írd le: teve!"], "step": {"t": "trace", "word": "teve"}},
    rep("Köszönöm szépen, állatok!"),
    {"t": "reward", "lines": ["st10_kaptal_cirkuszi_kalap"]},
]},
]
