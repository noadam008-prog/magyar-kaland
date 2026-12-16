# Chapter 6 – "Fürdés, öltözés, alvás", rewritten as connected stories (rules: see README.md).
#
# New letters: SZ (száj, lesson 2), H (haj, lesson 3), É (kéz, lesson 5), J (jelmez, lesson 11).
# A line is an existing audio key (e.g. "st6_folyik_viz") or new Hungarian text.

E = lambda t: {"k": t, "who": "emma"}
P = lambda t: {"k": t, "who": "papa"}
M = lambda t: {"k": t, "who": "mama"}
C = lambda t: {"k": t, "who": "cica"}
K = lambda t: {"k": t, "who": "kutya"}
B = lambda t: {"k": t, "who": "maci"}


def rep(text, **kw):
    return {"t": "repeat", "lines": ["mondd", text], "clip": text, **kw}


def ask(q, a, **kw):
    return {"t": "ask", "lines": [q], "clip": a, **kw}


def row(*ids):
    """The picture cards of a meet/find beat, spread evenly."""
    n = len(ids)
    return [{"id": i, "x": round((k + 0.5) / n, 3), "sz": 0.58} for k, i in enumerate(ids)]


def meet(line, *ids, **kw):
    return {"t": "meet", "props": [], "cast": row(*ids), "lines": line if isinstance(line, list) else [line],
            "prompt": "st_erintsd_meg", "who": list(ids), **kw}


def find(prompt, answer, order, reply, lines=None, **kw):
    b = {"t": "find", "props": [], "cast": row(*order), "prompt": prompt, "answer": answer,
         "among": [i for i in order if i != answer], "reply": reply if isinstance(reply, list) else [reply], **kw}
    if lines:
        b["lines"] = lines
    return b


def show(who, lines, *ids, **kw):
    """A character talks about the things on the picture cards beside them (nothing to tap)."""
    n = len(ids)
    cards = [{"id": i, "x": round(0.36 + 0.56 * (k / (n - 1) if n > 1 else 0.5), 3), "sz": 0.42} for k, i in enumerate(ids)]
    return {"t": "say", "props": [], "cast": [{"id": who, "x": 0.13}] + cards, "lines": lines, **kw}

LESSONS = [
# 1 ------------------------------------------------------------------ Jó reggelt, fürdőszoba!
# Goal: mama sends Emma to wash before breakfast; she (and the splashed cat) end up clean and dry.
{"id": "ch6_reggel", "beats": [
    {"t": "pet", "place": "bedroom", "night": False, "props": [], "cast": [{"id": "emma", "x": 0.4, "act": "sleep"}, {"id": "cica", "x": 0.72, "act": "sleep"}],
     "lines": ["st6_reggel_van"], "prompt": "st6_ebreszd_emmat", "who": "emma", "times": 2,
     "then": {"cast": {"emma": {"act": "happy"}}}, "reply": ["st6_emma_felebred"]},
    {"t": "say", "cast": [{"id": "emma", "x": 0.3}, {"id": "mama", "x": 0.7}],
     "lines": [M("Jó reggelt, Emma! Mosakodni kell."), M("st6_irany_furdoszoba")]},
    rep("st6_irany_furdoszoba"),
    show("emma", [E("Itt a mosdó, a vízcsap és a tükör.")], "mosdo", "vizcsap", "tukor", place="bathroom"),
    {"t": "tap", "place": "bathroom", "cast": [{"id": "emma", "x": 0.22}], "props": [{"id": "vizcsap", "x": 0.6, "y": 0.55, "s": 0.3}],
     "lines": [E("Megmosom a kezem.")], "prompt": "st6_nyisd_csapot", "target": "vizcsap",
     "reply": ["st6_folyik_viz", E("Jaj, ez hideg!")]},
    find("st6_melyik_meleg", "meleg_viz", ["hideg_viz", "meleg_viz"], "st6_meleg_viz_jo"),
    rep("st6_meleg_viz_jo", cast=[{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "cica", "x": 0.75}]),
    ask("Milyen a víz?", "A víz meleg.", cast=[{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "cica", "x": 0.75}]),
    {"t": "home", "place": "bathroom", "cast": [{"id": "emma", "x": 0.86, "sz": 0.62}], "props": [{"id": "mosdo", "x": 0.45, "y": 0.6, "s": 0.34}],
     "lines": [E("Kell szappan és törölköző is."), "st6_tedd_mosdohoz"], "items": ["szappan", "mosdokesztyu", "torolkozo"], "ask": True, "target": "mosdo"},
    ask("Mivel mos kezet Emma?", "Szappannal mos kezet.", cast=[{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "cica", "x": 0.75}], props=[]),
    {"t": "say", "lines": [E("Kész! Tiszta a kezem!")]},
    rep("Tiszta a kezem!"),
    {"t": "say", "cast": [{"id": "emma", "x": 0.3}, {"id": "cica", "x": 0.75, "act": "sad"}],
     "lines": [C("Miau! Én is vizes lettem!"), "A cica vizes mancsa nyomot hagyott."]},
    show("emma", [E("Vizes lett a csempe és a szőnyeg is!")], "csempe", "furdoszobaszonyeg"),
    {"t": "pet", "cast": [{"id": "emma", "x": 0.3}, {"id": "cica", "x": 0.7, "act": "sad"}], "lines": [E("Gyere, cica, megtöröllek!")],
     "prompt": "Töröld meg a cicát!", "who": "cica", "times": 3, "then": {"cast": {"cica": {"act": "happy"}}}, "reply": [C("Köszönöm, Emma!")]},
    {"t": "say", "lines": [E("Két törölközőnk van. Írjuk rá, melyik kié!")]},
    {"t": "step", "lines": ["Ez a cica törölközője. Rakd ki: cica!"], "step": {"t": "spell", "words": ["cica"], "n": 1}},
    {"t": "step", "lines": ["Ez Emma törölközője. Most írd le: Emma!"], "step": {"t": "trace", "word": "emma"}},
    {"t": "say", "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "mama", "x": 0.7, "act": "happy"}],
     "lines": [M("Szép tiszta vagy, Emma! Jöhet a reggeli.")]},
    {"t": "reward", "lines": ["st6_kaptal_kopeny"]},
]},

# 2 ------------------------------------------------------------------ Fogmosás
# Goal: the teddy's tooth hurts; Emma shows him how to brush until it no longer hurts.
{"id": "ch6_fogmosas", "beats": [
    {"t": "say", "place": "bathroom", "props": [], "cast": [{"id": "emma", "x": 0.3}, {"id": "maci", "x": 0.7, "act": "sad"}],
     "lines": ["st6_maci_foga_faj", E("Mi a baj, maci?")]},
    find("st6_mi_baja_macinak", "faj_a_foga", ["faj_a_hasa", "faj_a_foga", "faj_a_feje"], "st6_maci_mosson_fogat"),
    ask("Mi fáj a macinak?", "Fáj a foga.", cast=[{"id": "emma", "x": 0.3}, {"id": "maci", "x": 0.7, "act": "sad"}]),
    {"t": "say", "lines": [E("Gyere, maci, megmutatom!"), E("st6_fogat_mosunk")]},
    rep("st6_fogat_mosunk"),
    show("emma", [E("Kell fogkefe, fogkrém és pohár.")], "fogkefe", "fogkrem", "fogmoso_pohar"),
    {"t": "home", "place": "bathroom", "cast": [{"id": "emma", "x": 0.86, "sz": 0.62}], "props": [{"id": "fogmoso_pohar", "x": 0.45, "y": 0.6, "s": 0.34}],
     "lines": ["st6_keszitsuk_elo"], "items": ["fogkrem", "fogkefe"], "ask": True, "target": "fogmoso_pohar"},
    {"t": "step", "lines": ["Ez a maci pohara. Írjuk rá a nevét: maci!"], "step": {"t": "spell", "words": ["maci"], "n": 1}},
    show("emma", [E("st6_nyisd_ki_szad"), E("Látom a nyelved és a fogad!")], "szaj", "nyelv", "fog"),
    {"t": "pet", "place": "bathroom", "props": [], "cast": [{"id": "fog", "x": 0.5, "sz": 0.6}], "lines": ["st6_mossuk_fogat"],
     "prompt": "st6_erintsd_fogat", "who": "fog", "times": 3, "then": {"cast": {}}, "reply": ["st6_fenyes_fogak"]},
    ask("Mit mos a maci?", "A maci fogat mos.", cast=[{"id": "emma", "x": 0.3}, {"id": "maci", "x": 0.7, "act": "happy"}]),
    rep("st6_fenyes_fogak"),
    {"t": "say", "lines": [E("Nézd, maci, párás a tükör!"), E("Írjunk rá az ujjunkkal!")]},
    {"t": "step", "lines": ["Tiszta a szánk is. Írjuk a tükörre: száj!"], "step": {"t": "letter", "l": "sz", "word": "szaj"}},
    {"t": "step", "lines": ["És mi lett fényes? Írd a tükörre: fog!"], "step": {"t": "trace", "word": "fog"}},
    {"t": "say", "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "maci", "x": 0.7, "act": "happy"}],
     "lines": [E("st6_mosolyogj"), B("Már nem fáj a fogam!")]},
    rep("Már nem fáj a fogam!"),
    {"t": "reward", "lines": ["st6_kaptal_kek_masni"]},
]},

# 3 ------------------------------------------------------------------ Fésülködés
# Goal: Emma's hair is a mess; mama combs it, Emma sees her curls in the mirror, asks for a pigtail and is photographed with it.
{"id": "ch6_haj", "beats": [
    {"t": "say", "place": "bedroom", "night": False, "props": [], "cast": [{"id": "emma", "x": 0.35, "act": "sad"}, {"id": "mama", "x": 0.72}],
     "lines": ["st6_kocos_haj", M("Gyere, megfésüllek!")]},
    ask("Milyen Emma haja?", "Emma haja kócos."),
    {"t": "step", "lines": [M("Hozom a fésűs dobozt."), "Rá van írva, mihez kell: haj!"], "step": {"t": "letter", "l": "h", "word": "haj"}},
    show("mama", [M("Van benne fésű, hajkefe és hajszárító.")], "fesu", "hajkefe", "hajszarito"),
    {"t": "drag", "place": "bedroom", "props": [], "cast": [{"id": "mama", "x": 0.75}], "lines": [M("st6_kerem_fesut")], "prompt": "st_vidd_oda",
     "items": ["hajszarito", "fesu", "hajkefe"], "answer": "fesu", "to": "mama", "reply": ["st6_fesulkodunk"]},
    rep("st6_kerem_fesut"),
    find("st6_melyik_gondor", "gondor_haj", ["sima_haj", "voros_haj", "gondor_haj", "barna_haj"], "st6_gondor_haj",
         lines=[M("Már nem kócos!"), M("st6_nezd_tukorben"), E("Jé, göndör a hajam!")]),
    rep("st6_gondor_haj", cast=[{"id": "emma", "x": 0.35, "act": "happy"}, {"id": "mama", "x": 0.72}]),
    show("mama", [M("Lehet benne csat, hajpánt, masni vagy copf.")], "csat", "hajpant", "masni", "copf"),
    ask(M("st6_milyen_frizura"), "Copfot szeretnék.", cast=[{"id": "emma", "x": 0.35}, {"id": "mama", "x": 0.72}]),
    find("q_copf", "copf", ["csat", "copf", "masni", "hajpant"], "st6_copfot_csinalunk"),
    {"t": "say", "cast": [{"id": "emma", "x": 0.35, "act": "happy"}, {"id": "mama", "x": 0.72}], "lines": [E("Szép a copfom!")]},
    rep("Szép a copfom!"),
    {"t": "step", "lines": [M("Lefényképezlek!"), "Írjuk a kép alá: copf!"], "step": {"t": "spell", "words": ["copf"], "n": 1}},
    {"t": "step", "lines": [M("A fésű visszamegy a dobozba."), "Most írd le: haj!"], "step": {"t": "trace", "word": "haj"}},
    {"t": "reward", "lines": ["st6_kaptal_copf"]},
]},

# 4 ------------------------------------------------------------------ Az arcom
# Goal: Emma wants to draw her face for papa, so she studies it in the mirror, draws it and gives it to him.
{"id": "ch6_arc", "beats": [
    {"t": "say", "place": "desk", "night": False, "props": [], "cast": [{"id": "emma", "x": 0.3}, {"id": "cica", "x": 0.7}],
     "lines": [E("Lerajzolom az arcomat papának!"), E("De milyen az arcom? Megnézem a tükörben!")]},
    {"t": "pet", "place": "bathroom", "night": False, "props": [], "cast": [{"id": "emma", "x": 0.2}, {"id": "tukor", "x": 0.65, "sz": 0.6}],
     "lines": ["Párás a tükör. Emma nem látja magát."], "prompt": "Töröld le a tükröt!", "who": "tukor", "times": 3,
     "reply": ["st6_tukorben_latom"]},
    rep("st6_tukorben_latom"),
    show("emma", [E("Van szemem, szemöldököm, orrom és fülem.")], "szem", "szemoldok", "orr", "ful"),
    {"t": "say", "cast": [{"id": "emma", "x": 0.3}, {"id": "cica", "x": 0.7}], "lines": [C("Miau! Én is látlak!"), "A cica nézi Emma arcát."]},
    find("q_orr", "orr", ["szem", "ful", "orr", "szemoldok"], "st6_ez_az_orrom", lines=["A cica megszagolja Emmát."]),
    ask(C("Mi ez, Emma?"), "Ez az orrom.", cast=[{"id": "emma", "x": 0.18}, {"id": "orr", "x": 0.52, "sz": 0.45}, {"id": "cica", "x": 0.85}]),
    {"t": "pet", "cast": [{"id": "emma", "x": 0.25}, {"id": "cica", "x": 0.65}], "lines": ["st6_cica_orra"], "prompt": "st6_erintsd_cica_orrat",
     "who": "cica", "times": 1, "then": {"cast": {"cica": {"act": "happy"}}}, "reply": [C("st_miau")]},
    find("q_ful", "ful", ["nyak", "ful", "arc", "fej"], "st6_ez_a_fulem", lines=["A cicának füle is van. És Emmának?"]),
    rep("st6_ez_a_fulem", cast=[{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "cica", "x": 0.7}]),
    {"t": "say", "cast": [{"id": "emma", "x": 0.18}, {"id": "szeplok", "x": 0.52, "sz": 0.45}, {"id": "cica", "x": 0.85}],
     "lines": ["st6_cica_szeplo", C("Nekem nincsenek szeplőim!")]},
    ask("Kinek vannak szeplői?", "Emmának vannak szeplői."),
    show("emma", [E("Most már tudom, milyen az arcom!"), "Emma fejet rajzol, nyakat és piros orcát."], "fej", "nyak", "orca", place="desk"),
    {"t": "step", "cast": [{"id": "emma", "x": 0.3}, {"id": "cica", "x": 0.7}], "lines": ["Kész a rajz. Írjuk alá, mi ez: fej!"], "step": {"t": "spell", "words": ["fej"], "n": 1}},
    {"t": "step", "lines": ["A két szem mellé is írunk. Írd le: szem!"], "step": {"t": "trace", "word": "szem"}},
    {"t": "say", "place": "throne", "cast": [{"id": "emma", "x": 0.3}, {"id": "papa", "x": 0.7, "act": "happy"}], "lines": [P("De szép rajz! Van szeme, orra, füle.")]},
    ask(P("Ki van a rajzon?"), "Én vagyok a rajzon."),
    {"t": "reward", "lines": ["st6_kaptal_csat"]},
]},

# 5 ------------------------------------------------------------------ A kezem és a hasam
# Goal: papa leads the morning exercise and the lazy cat must join in; after hands, arms and belly they rest and draw.
{"id": "ch6_kez", "beats": [
    {"t": "say", "place": "playroom", "night": False, "props": [], "cast": [{"id": "papa", "x": 0.2, "act": "dance"}, {"id": "emma", "x": 0.5, "act": "dance"}, {"id": "cica", "x": 0.82, "act": "sleep"}],
     "lines": [P("st6_tornazzunk"), "A cica lusta. Csak fekszik."]},
    rep("st6_tornazzunk"),
    {"t": "copy", "place": "playroom", "props": [], "cast": [{"id": "emma", "x": 0.18, "act": "dance"}, {"id": "kutya", "x": 0.5, "act": "run"}, {"id": "papa", "x": 0.82, "act": "dance"}],
     "lines": [E("Gyere, cica, tornázz velünk!")], "prompt": "Vidd oda a cicát valakihez!", "who": "cica",
     "copies": {"emma": "A cica is táncol!", "kutya": "A cica is fut!", "papa": "A cica is táncol!"}, "n": 2},
    ask("Mit csinál a cica?", "A cica tornázik."),
    show("papa", [P("Először a kezünket tornáztatjuk."), P("Nyisd ki az ujjaid! Most csinálj öklöt!")], "kez", "ujj", "okol"),
    ask(P("Mi ez, Emma?"), "Ez a kezem.", cast=[{"id": "papa", "x": 0.18}, {"id": "kez", "x": 0.5, "sz": 0.45}, {"id": "emma", "x": 0.82}]),
    find("q_konyok", "konyok", ["vall", "konyok", "kar", "mellkas"], "st6_ez_a_konyok", lines=["Most a karunk jön.", "st6_emeld_fel"]),
    rep("st6_ez_a_konyok", cast=[{"id": "papa", "x": 0.25}, {"id": "emma", "x": 0.7, "act": "dance"}]),
    {"t": "say", "lines": [P("st6_szivd_be"), "Emma hasa nagy lesz, mint egy lufi!"]},
    find("q_has", "has", ["hat", "derek", "has", "tudo"], "st6_cica_hasa"),
    rep("st6_cica_hasa", cast=[{"id": "papa", "x": 0.25}, {"id": "emma", "x": 0.7, "act": "happy"}]),
    {"t": "say", "cast": [{"id": "emma", "x": 0.3}, {"id": "cica", "x": 0.7, "act": "sleep"}], "lines": ["A cica elfáradt a tornában.", "A hátán fekszik. Látszik a hasa!"]},
    ask("Hol fekszik a cica?", "A hátán fekszik."),
    {"t": "pet", "cast": [{"id": "emma", "x": 0.25}, {"id": "cica", "x": 0.6, "act": "happy"}], "lines": [C("Vakard meg a hasam!")], "prompt": "st6_vakard_hasat",
     "who": "cica", "times": 3, "then": {"cast": {"cica": {"act": "happy"}}}, "reply": [C("st_miau")]},
    {"t": "step", "cast": [{"id": "papa", "x": 0.2}, {"id": "emma", "x": 0.5}, {"id": "cica", "x": 0.82}],
     "lines": [P("Vége a tornának! Most pihenünk és rajzolunk."), P("Körberajzolom a kezed."), "Írjuk a rajz alá: kéz!"], "step": {"t": "letter", "l": "é", "word": "kez"}},
    {"t": "step", "lines": ["A cica is rányomja a mancsát a rajzra.", "Írd alá a nevét: cica!"], "step": {"t": "trace", "word": "cica"}},
    {"t": "step", "lines": [E("Mamának is rajzolok egy kezet!"), "Rakd ki alá: kéz!"], "step": {"t": "spell", "words": ["kez"], "n": 1}},
    {"t": "reward", "lines": ["st6_kaptal_esokalap"]},
]},

# 6 ------------------------------------------------------------------ A lábam
# Goal: Emma walks barefoot and the dog runs off with her shoe; she finds him, trades a bone for it and puts the shoe away safely.
{"id": "ch6_lab", "beats": [
    {"t": "say", "place": "garden", "night": False, "props": [], "cast": [{"id": "emma", "x": 0.35, "act": "run"}],
     "lines": ["st6_mezitlab", E("Csiklandoz a fű!")]},
    rep("Csiklandoz a fű!"),
    show("emma", [E("Magas a fű! Csiklandozza a bokámat és a combomat.")], "boka", "comb"),
    ask("Mit csiklandoz a fű?", "A lábamat csiklandozza.", cast=[{"id": "emma", "x": 0.25}, {"id": "lab", "x": 0.68, "sz": 0.45}]),
    {"t": "say", "cast": [{"id": "emma", "x": 0.3, "act": "sad"}, {"id": "kutya", "x": 0.72, "act": "run"}],
     "lines": ["Jaj! A kutya elvitte Emma cipőjét!", "A kutya elbújt a kertben."]},
    find("q_terd", "terd", ["terd", "boka", "comb", "labujj"], "st6_ez_a_terdem",
         lines=[E("Benézek a bokor alá!"), "Emma letérdel a fűbe. Zöld lett valamije!"]),
    rep("st6_ez_a_terdem", cast=[{"id": "emma", "x": 0.35, "act": "sad"}]),
    {"t": "seek", "place": "garden", "cast": [], "props": [], "lines": ["Hol van a kutya?"],
     "spots": [{"pic": "bokor", "x": 0.2, "y": 0.66, "s": 0.3, "hide": "kutya"}, {"pic": "virag", "x": 0.55, "y": 0.72, "s": 0.24},
               {"pic": "ko", "x": 0.84, "y": 0.8, "s": 0.22}], "order": ["kutya"], "say": {"kutya": "Vau, vau!"}},
    ask("Hol bújt el a kutya?", "A bokor mögött.", cast=[{"id": "emma", "x": 0.3}, {"id": "kutya", "x": 0.72, "act": "happy"}]),
    {"t": "say", "lines": [E("Kutya, kérem a cipőmet!"), K("Vau! Visszaadom, ha kapok csontot!")]},
    {"t": "say", "cast": [{"id": "kutya", "x": 0.5, "act": "happy"}, {"id": "csont", "x": 0.82, "sz": 0.4}], "lines": ["st6_kutya_csont", "Emma visszakapta a cipőjét."]},
    rep("st6_kutya_csont"),
    find("q_labujj", "labujj", ["labujj", "labfej", "csont", "boka"], "st6_ot_labujj", lines=[E("Előbb megszámolom, megvan-e minden lábujjam!")]),
    ask("st6_szamold_labujj", "Öt lábujjam van.", cast=[{"id": "emma", "x": 0.35, "act": "happy"}, {"id": "kutya", "x": 0.75}]),
    {"t": "step", "lines": ["Emma zöld lába nyomot hagy a kövön.", "Rakd ki a nyom mellé: láb!"], "step": {"t": "spell", "words": ["lab"], "n": 1}},
    {"t": "step", "place": "corridor", "cast": [{"id": "emma", "x": 0.3}, {"id": "kutya", "x": 0.72}],
     "lines": ["Emma a polcra teszi a cipőjét.", "Írd a polcra, hogy a kutya is tudja: cipő!"], "step": {"t": "trace", "word": "cipo"}},
    {"t": "reward", "lines": ["st6_kaptal_tornacipo"]},
]},

# 7 ------------------------------------------------------------------ Jaj, fáj!
# Goal: one accident, three patients: Emma chased the cookie-thief cat and fell, papa bumped his head running to help;
# the doctor bag heals Emma's knee first, then doctor Emma finds out what hurts the cat and papa until everybody is well.
{"id": "ch6_fajdalom", "beats": [
    {"t": "say", "place": "garden", "night": False, "props": [], "cast": [{"id": "emma", "x": 0.4, "act": "sad"}, {"id": "cica", "x": 0.8, "act": "run"}],
     "lines": ["A cica sütit lopott. Emma utána szaladt.", "st6_elesett", E("Jaj, fáj a térdem!")]},
    ask(M("Mi fáj, Emma?"), "Fáj a térdem.", cast=[{"id": "emma", "x": 0.35, "act": "sad"}, {"id": "mama", "x": 0.72}]),
    {"t": "say", "place": "bathroom", "lines": [M("Ne sírj, meggyógyítjuk!"), M("st6_doktor")]},
    show("mama", [M("Van benne sebtapasz, kötés és csipesz.")], "sebtapasz", "kotes", "csipesz"),
    {"t": "say", "cast": [{"id": "emma", "x": 0.3, "act": "sad"}, {"id": "cica", "x": 0.72, "act": "run"}],
     "lines": ["Jaj, a cica kiborította a doktortáskát!", "Mi való a táskába, és mi a konyhába?"]},
    {"t": "sort", "bins": [{"world": "furdo", "icon": "kad", "items": ["sebtapasz", "kotes", "merleg"]}, {"world": "konyha", "icon": "labas", "items": ["bogre", "tal", "villa"]}]},
    {"t": "drag", "place": "bathroom", "props": [], "cast": [{"id": "emma", "x": 0.75, "act": "sad"}], "lines": ["st6_faj_terde"], "prompt": "st6_add_sebtapaszt",
     "items": ["kotes", "sebtapasz", "csipesz"], "answer": "sebtapasz", "to": "emma", "then": {"cast": {"emma": {"act": "happy"}}}, "reply": [E("st6_mar_nem_faj")]},
    rep("st6_mar_nem_faj"),
    {"t": "say", "cast": [{"id": "emma", "x": 0.3}, {"id": "cica", "x": 0.7, "act": "sad"}],
     "lines": ["A cica nyávog. Valami fáj neki.", E("Most én leszek a doktor!")]},
    {"t": "step", "lines": ["Írjuk ki a doktor nevét az ajtóra: Emma!"], "step": {"t": "trace", "word": "emma"}},
    find("st6_cica_mi_faj", "faj_a_hasa", ["faj_a_feje", "faj_a_hasa", "faj_a_foga"], "st6_tul_sok_suti"),
    ask("Mi fáj a cicának?", "Fáj a hasa.", cast=[{"id": "emma", "x": 0.3}, {"id": "cica", "x": 0.7, "act": "sad"}]),
    {"t": "step", "lines": ["Emma doktor felírja a füzetébe: has.", "Rakd ki: has!"], "step": {"t": "spell", "words": ["has"], "n": 1}},
    {"t": "say", "cast": [{"id": "emma", "x": 0.3}, {"id": "papa", "x": 0.7, "act": "sad"}],
     "lines": ["Papa szaladt segíteni, és beverte a fejét.", E("Jöhet a következő beteg!")]},
    find("st6_papa_mi_faj", "faj_a_feje", ["faj_a_foga", "faj_a_hasa", "faj_a_feje"], "st6_pihenj"),
    ask(E("Mi fáj, papa?"), "Fáj a fejem.", cast=[{"id": "emma", "x": 0.3}, {"id": "papa", "x": 0.7, "act": "sad"}]),
    {"t": "step", "lines": [E("Pihenj, papa!"), "Emma ezt is felírja. Írd le: fej!"], "step": {"t": "trace", "word": "fej"}},
    rep("Pihenj, papa!"),
    {"t": "pet", "place": "bathroom", "props": [], "cast": [{"id": "emma", "x": 0.35, "act": "happy"}, {"id": "cica", "x": 0.7}], "lines": ["st6_mindenki_jol"],
     "prompt": "st_olelj_cicat", "who": "cica", "times": 1},
    {"t": "reward", "lines": ["st6_kaptal_sal"]},
]},

# 8 ------------------------------------------------------------------ Öltözzünk fel!
# Goal: Emma is still in pyjamas and must get dressed, piece by piece, to leave for kindergarten.
{"id": "ch6_oltozes", "beats": [
    {"t": "say", "place": "bedroom", "night": False, "props": [], "cast": [{"id": "emma", "x": 0.4}, {"id": "mama", "x": 0.75}],
     "lines": [M("st6_siess_ovi"), E("De még pizsamában vagyok!")]},
    ask(M("Hova megyünk, Emma?"), "Az óvodába megyünk."),
    {"t": "drag", "place": "bedroom", "props": [], "cast": [{"id": "emma", "x": 0.75}], "lines": [M("Gyorsan öltözzünk fel!"), "st6_eloszor"], "prompt": "st6_add_ra_bugyit",
     "items": ["polo", "bugyi", "zokni"], "answer": "bugyi", "to": "emma", "reply": ["st6_jo"]},
    {"t": "drag", "place": "bedroom", "props": [], "cast": [{"id": "emma", "x": 0.75}], "lines": [], "prompt": "st6_add_ra_polot",
     "items": ["ing", "polo", "bluz"], "answer": "polo", "to": "emma", "reply": [E("Rajtam van a póló!")]},
    rep("Rajtam van a póló!"),
    find("st6_meleg_van_mit", "rovidnadrag", ["melegito", "farmer", "rovidnadrag", "kertesznadrag"], "st6_nyaron_rovid",
         lines=["st6_nadragok", M("Farmer, melegítő, rövidnadrág vagy kertésznadrág?")]),
    rep("st6_nyaron_rovid", cast=[{"id": "emma", "x": 0.4, "act": "happy"}, {"id": "mama", "x": 0.75}]),
    ask("Mit vesz fel Emma?", "Rövidnadrágot vesz fel."),
    show("mama", ["st6_labra", M("Van zokni, harisnya és harisnyanadrág.")], "zokni", "harisnya", "harisnyanadrag"),
    ask(M("Mit húzol a lábadra, Emma?"), "Zoknit húzok.", cast=[{"id": "emma", "x": 0.4}, {"id": "mama", "x": 0.75}]),
    {"t": "say", "lines": [M("Az oviba váltóruha is kell."), M("Írjuk fel, mit teszünk a zsákba!")]},
    {"t": "step", "lines": ["Rakd ki a listát: póló és zokni!"], "step": {"t": "spell", "words": ["polo", "zokni"], "n": 2}},
    {"t": "step", "lines": ["A zsákra ráírjuk, hogy kié. Most írd le: Emma!"], "step": {"t": "trace", "word": "emma"}},
    {"t": "say", "cast": [{"id": "emma", "x": 0.4, "act": "happy"}, {"id": "mama", "x": 0.75, "act": "happy"}],
     "lines": [E("st6_kesz_vagyunk"), M("Ügyes vagy! Indulhatunk az óvodába.")]},
    rep("st6_kesz_vagyunk"),
    {"t": "reward", "lines": ["st6_kaptal_pulover"]},
]},

# 9 ------------------------------------------------------------------ Gombok és zsebek
# Goal: it snowed and Emma wants a snowman; she dresses warmly, builds it and dresses the snowman like papa.
{"id": "ch6_gomb", "beats": [
    {"t": "say", "place": "winter", "night": False, "props": [], "cast": [{"id": "emma", "x": 0.35}, {"id": "papa", "x": 0.72}],
     "lines": [E("Esett a hó! Építsünk hóembert!"), P("st6_hideg_kint")]},
    rep("Építsünk hóembert!"),
    show("papa", [P("Itt a pulóver, a kardigán és a dzseki.")], "pulover", "kardigan", "dzseki"),
    ask(P("Mit veszel fel, Emma?"), "Pulóvert veszek fel.", cast=[{"id": "emma", "x": 0.35}, {"id": "papa", "x": 0.72}]),
    show("papa", [P("st6_nezd_kabatot"), P("Van rajta gomb, zseb, öv és cipzár.")], "gomb", "zseb", "ov", "cipzar"),
    {"t": "pet", "place": "winter", "props": [], "cast": [{"id": "cipzar", "x": 0.5, "sz": 0.6}], "lines": ["A kabát nyitva van. Emma fázik!"],
     "prompt": "st6_huzd_fel_cipzart", "who": "cipzar", "times": 2, "reply": ["st6_cipzar_fent"]},
    rep("st6_cipzar_fent", cast=[{"id": "emma", "x": 0.35}, {"id": "papa", "x": 0.72}]),
    {"t": "drag", "place": "winter", "cast": [{"id": "emma", "x": 0.72, "act": "sad"}], "lines": [E("Hideg a fülem!")], "prompt": "Add rá a sapkát!",
     "items": ["sapka", "cipo", "zokni"], "answer": "sapka", "to": "emma", "then": {"cast": {"emma": {"wear": ["sapka"], "act": "idle"}}}, "reply": [E("Meleg a sapkám!")]},
    rep("Meleg a sapkám!"),
    {"t": "drag", "lines": [E("A nyakam még fázik!")], "prompt": "Add rá a sálat!", "items": ["kabat", "sal", "sapka"], "answer": "sal", "to": "emma",
     "then": {"cast": {"emma": {"wear": ["sapka", "sal"], "act": "happy"}}}, "reply": ["Emma felveszi a sálat."]},
    ask("Mi van Emma nyakában?", "Sál van a nyakában."),
    {"t": "grow", "place": "snow", "cast": [{"id": "emma", "x": 0.18, "wear": ["sapka", "sal"]}, {"id": "papa", "x": 0.85}],
     "props": [{"id": "snowman", "e": "⚪", "x": 0.52, "y": 0.58, "s": 0.12}], "lines": ["Emma és papa hóembert épít."], "prompt": "Érintsd meg a hógolyót!",
     "target": "snowman", "stages": ["⚪", "⛄", "☃️"], "then": {"cast": {"emma": {"act": "happy"}, "papa": {"act": "happy"}}}, "reply": ["Kész a hóember!"]},
    {"t": "step", "lines": [E("A hóembernek is kell gomb!"), "Emma a hóba írja egy bottal: gomb. Írd le te is!"], "step": {"t": "trace", "word": "gomb"}},
    {"t": "step", "lines": ["A hóember sálat is kapott. Rakd ki a hóba: sál!"], "step": {"t": "spell", "words": ["sal"], "n": 1}},
    {"t": "say", "props": [], "cast": [{"id": "emma", "x": 0.35, "wear": ["sapka", "sal"]}, {"id": "papa", "x": 0.72}],
     "lines": [E("A hóember olyan, mint papa!"), P("Akkor az kell neki, amit én hordok a bálban.")]},
    find("st6_mit_vesz_papa", "nyakkendo", ["kucsma", "kesztyu", "nyakkendo", "szur_2"], "st6_papa_nyakkendo", lines=["st6_papa_ruhai"]),
    ask("Mit köt papa a nyakába?", "Papa nyakkendőt köt.", cast=[{"id": "emma", "x": 0.35, "wear": ["sapka", "sal"]}, {"id": "papa", "x": 0.72, "act": "happy"}]),
    {"t": "say", "lines": ["A hóember is nyakkendőt kapott. Milyen elegáns!"]},
    {"t": "reward", "lines": ["st6_kaptal_kertesz"]},
]},

# 10 ----------------------------------------------------------------- Cipők
# Goal: the cat mixed up the shoes; Emma needs the right pair for each thing she does today (puddles, sunshine,
# a run with the dog, slippers at home), gets the trainers back from the hiding cat and labels the shelf so they stay in order.
{"id": "ch6_cipo", "beats": [
    {"t": "say", "place": "corridor", "night": False, "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "sad"}, {"id": "cica", "x": 0.7, "act": "run"}],
     "lines": ["st6_cica_cipok", E("Jaj, cica! Nem találom a cipőmet!")]},
    find("st6_mit_vegyunk", "gumicsizma", ["szandal", "gumicsizma", "papucs", "tornacipo"], "st6_tocsogo", lines=["st6_esik_tocsogo"]),
    rep("st6_tocsogo", cast=[{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "cica", "x": 0.7}]),
    ask("Mit veszünk fel esőben?", "Gumicsizmát veszünk fel."),
    {"t": "pet", "props": [], "cast": [{"id": "gumicsizma", "x": 0.5, "sz": 0.6}], "lines": ["Jaj, sáros lett a gumicsizma!"],
     "prompt": "Töröld le róla a sarat!", "who": "gumicsizma", "times": 3, "reply": ["Tiszta! Mehet vissza a polcra."]},
    find("st6_mit_vegyunk", "szandal", ["csizma", "szandal", "cipo", "papucs"], "st6_nyaron_szandal", lines=["Elállt az eső.", "st6_sut_a_nap"]),
    rep("st6_nyaron_szandal", cast=[{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "cica", "x": 0.7}]),
    ask("Mit veszel fel nyáron?", "Szandált veszek fel."),
    {"t": "say", "cast": [{"id": "emma", "x": 0.3, "act": "sad"}, {"id": "kutya", "x": 0.7, "act": "run"}],
     "lines": [K("Vau! Gyere futni, Emma!"), "st6_futni_megyunk", E("De hol a tornacipőm? A cica vitte el!")]},
    {"t": "seek", "place": "corridor", "cast": [], "props": [], "lines": ["st5_keresd_meg"],
     "spots": [{"pic": "polc", "x": 0.2, "y": 0.6, "s": 0.28}, {"pic": "szekreny", "x": 0.55, "y": 0.62, "s": 0.3, "hide": "cica", "line": "st5_szekrenyben"},
               {"pic": "szonyeg", "x": 0.84, "y": 0.82, "s": 0.26}], "order": ["cica"], "say": {"cica": "st_miau"}},
    {"t": "say", "place": "corridor", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "run"}, {"id": "kutya", "x": 0.7, "act": "run"}],
     "lines": ["A cica a tornacipőn aludt a szekrényben!", "st6_futunk"]},
    rep("st6_futunk"),
    {"t": "say", "cast": [{"id": "emma", "x": 0.3}, {"id": "cica", "x": 0.7, "act": "sad"}],
     "lines": ["Emma hazaér, és felveszi a papucsát.", C("Bocsánat, Emma! Többé nem keverem össze."), E("Írjunk címkét a polcra, cica!")]},
    {"t": "step", "lines": ["Ide jönnek a cipők. Rakd ki: cipő!"], "step": {"t": "spell", "words": ["cipo"], "n": 1}},
    {"t": "step", "lines": ["Ide jönnek a csizmák. Írd le: csizma!"], "step": {"t": "trace", "word": "csizma"}},
    {"t": "say", "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "cica", "x": 0.7, "act": "happy"}], "lines": ["Most minden cipő a helyén van a polcon."]},
    {"t": "reward", "lines": ["st6_kaptal_gumicsizma"]},
]},

# 11 ----------------------------------------------------------------- Mama ékszerei
# Goal: mama is getting ready for the ball and the cat spilled her jewels; Emma helps her, then dresses up to go too.
{"id": "ch6_ekszer", "beats": [
    {"t": "say", "place": "throne", "night": False, "props": [], "cast": [{"id": "mama", "x": 0.3}, {"id": "emma", "x": 0.6}, {"id": "cica", "x": 0.85, "act": "run"}],
     "lines": ["st6_mama_bal_keszul", "Jaj! A cica leverte az ékszeres dobozt!"]},
    {"t": "home", "place": "throne", "cast": [{"id": "emma", "x": 0.86, "sz": 0.62}], "props": [{"id": "kincseslada", "x": 0.45, "y": 0.62, "s": 0.36}],
     "lines": ["Tedd vissza az ékszereket a dobozba!"], "items": ["nyaklanc", "gyuru", "karkoto"], "ask": True, "target": "kincseslada"},
    {"t": "step", "lines": [M("Köszönöm, Emma!"), "Írjuk rá a dobozra, mi van benne: ékszer!"], "step": {"t": "spell", "words": ["ekszer"], "n": 1}},
    show("mama", [M("Megvan a fülbevalóm, a rúzsom és a kézitáskám.")], "fulbevalo", "ruzs", "kezitaska"),
    {"t": "drag", "place": "throne", "props": [], "cast": [{"id": "mama", "x": 0.75}], "lines": [M("st6_kerem_nyaklancot")], "prompt": "st_vidd_oda",
     "items": ["gyuru", "nyaklanc", "karkoto"], "answer": "nyaklanc", "to": "mama", "reply": [E("st6_gyonyoru")]},
    rep("st6_gyonyoru"),
    ask("Mit kért mama?", "Mama a nyakláncot kérte."),
    {"t": "say", "cast": [{"id": "mama", "x": 0.3}, {"id": "emma", "x": 0.7, "act": "sad"}], "lines": [E("Én is bálba megyek!"), "st6_emma_is_oltozik"]},
    show("emma", [E("Kalap? Napszemüveg? Ez nem báli ruha!")], "kalap", "napszemuveg"),
    find("q_jelmez", "jelmez", ["kalap", "jelmez", "kendo", "szemuveg"], "st6_katica_leszek", lines=["st6_jelmez"]),
    ask(M("Mi leszel a bálban, Emma?"), "Katica leszek.", cast=[{"id": "mama", "x": 0.3}, {"id": "emma", "x": 0.7, "act": "happy"}]),
    {"t": "step", "lines": [M("Jelmezbál lesz!"), "Írjuk rá a meghívóra: jelmez!"], "step": {"t": "letter", "l": "j", "word": "jelmez"}},
    {"t": "say", "cast": [{"id": "mama", "x": 0.3, "act": "dance"}, {"id": "emma", "x": 0.7, "act": "dance"}], "lines": [M("Kész vagyunk, katica?"), E("Megyünk a bálba!")]},
    rep("Megyünk a bálba!"),
    {"t": "reward", "lines": ["st6_kaptal_gyongysor"]},
]},

# 12 ----------------------------------------------------------------- Fürdés
# Goal: Emma's clothes are stained, so it is bath time; by the end she is clean and wrapped in her robe.
{"id": "ch6_furdes", "beats": [
    {"t": "say", "place": "bathroom", "night": False, "props": [], "cast": [{"id": "emma", "x": 0.35}, {"id": "papa", "x": 0.72}],
     "lines": [P("st6_furdes_ido"), "st6_folt_a_ruhan", P("st6_piszkos_ruha")]},
    {"t": "tap", "place": "bathroom", "cast": [{"id": "emma", "x": 0.2}], "props": [{"id": "vizcsap", "x": 0.6, "y": 0.55, "s": 0.28}], "lines": ["st6_engedjunk_vizet"],
     "prompt": "st6_nyisd_csapot", "target": "vizcsap", "reply": ["st6_tele_a_kad"]},
    rep("st6_tele_a_kad"),
    ask(P("Milyen a víz, Emma?"), "A víz meleg.", cast=[{"id": "emma", "x": 0.35}, {"id": "papa", "x": 0.72}], props=[]),
    show("papa", [P("Itt a sampon, a kefe és a körömkefe.")], "sampon", "kefe", "koromkefe"),
    {"t": "drag", "place": "bathroom", "props": [], "cast": [{"id": "emma", "x": 0.75}], "lines": ["st6_hajat_mosunk"], "prompt": "st6_add_sampont",
     "items": ["szappan", "sampon", "kefe"], "answer": "sampon", "to": "emma", "reply": ["st6_sok_hab"]},
    rep("st6_sok_hab"),
    {"t": "pet", "cast": [{"id": "emma", "x": 0.5}], "lines": [P("Csukd be a szemed, Emma!")], "prompt": "Mosd meg Emma haját!", "who": "emma", "times": 3,
     "then": {"cast": {"emma": {"act": "happy"}}}, "reply": [E("Tiszta a hajam!")]},
    rep("Tiszta a hajam!"),
    {"t": "step", "lines": ["A kádban betűk úsznak.", "Rakd ki belőlük: kád!"], "step": {"t": "spell", "words": ["kad"], "n": 1}},
    {"t": "step", "lines": ["Emma a habba ír az ujjával. Írd le: haj!"], "step": {"t": "trace", "word": "haj"}},
    {"t": "say", "cast": [{"id": "emma", "x": 0.3}, {"id": "papa", "x": 0.7, "act": "happy"}], "lines": [E("Papa, a te arcod is habos!"), "st6_papa_borotva"]},
    ask("Mit csinál papa?", "Papa borotválkozik."),
    show("papa", ["Emma kiszáll a kádból.", P("Gyere, itt a puha fürdőköpenyed!")], "furdokopeny"),
    ask("Milyen most Emma?", "st6_mar_tiszta", cast=[{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "papa", "x": 0.7}]),
    {"t": "reward", "lines": ["st6_kaptal_szoknya"]},
]},

# 13 ----------------------------------------------------------------- Csomagoljunk!
# Goal: the family travels to the sea tomorrow; Emma packs the bag (the cat sneaks in) and they arrive and board the boat.
{"id": "ch6_csomag", "beats": [
    {"t": "say", "place": "bedroom", "night": False, "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "papa", "x": 0.7}],
     "lines": [P("st6_holnap_utazunk"), P("A tengerhez megyünk!")]},
    rep("st6_holnap_utazunk"),
    ask(P("Hova utazunk, Emma?"), "A tengerhez utazunk."),
    {"t": "step", "lines": [P("Írjunk listát, hogy mit viszünk!"), "Sütni fog a nap. Rakd ki a listára: kalap!"], "step": {"t": "spell", "words": ["kalap"], "n": 1}},
    show("papa", [P("Itt a táska. Kell fürdőruha és napolaj is.")], "kezipoggyasz", "furdoruha", "napolaj"),
    {"t": "home", "place": "bedroom", "cast": [{"id": "emma", "x": 0.86, "sz": 0.62}], "props": [{"id": "kezipoggyasz", "x": 0.45, "y": 0.6, "s": 0.34}],
     "lines": ["st6_mit_viszunk"], "items": ["furdoruha", "napolaj", "kalap", "rovidnadrag"], "ask": True, "target": "kezipoggyasz"},
    ask("Mit viszünk a tengerhez?", "Fürdőruhát viszünk.", cast=[{"id": "emma", "x": 0.3}, {"id": "papa", "x": 0.7}], props=[]),
    {"t": "step", "lines": [P("Ne vesszen el a táska!"), "Írd rá a neved: Emma!"], "step": {"t": "trace", "word": "emma"}},
    {"t": "tap", "place": "bedroom", "cast": [{"id": "emma", "x": 0.2}], "props": [{"id": "kezipoggyasz", "x": 0.58, "y": 0.6, "s": 0.34}],
     "lines": ["Jaj, mozog a táska! Valaki van benne."], "prompt": "Nyisd ki a táskát!", "target": "kezipoggyasz", "reply": ["Miau! A cica bújt el a táskában."]},
    {"t": "say", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "cica", "x": 0.7, "act": "happy"}], "lines": [C("Én is jövök a tengerhez!")]},
    rep("Én is jövök a tengerhez!"),
    {"t": "say", "place": "beach", "cast": [{"id": "papa", "x": 0.2}, {"id": "emma", "x": 0.5}, {"id": "cica", "x": 0.8}],
     "lines": ["Másnap megérkeznek. Hajóra szállnak!", P("st6_a_hajon")]},
    find("st6_mi_kell_hajon", "mentomelleny", ["napolaj", "mentomelleny", "kalap", "furdoruha"], "st6_mentomelleny_hajon"),
    rep("st6_mentomelleny_hajon", cast=[{"id": "papa", "x": 0.2}, {"id": "emma", "x": 0.5, "act": "happy"}, {"id": "cica", "x": 0.8, "act": "happy"}]),
    {"t": "reward", "lines": ["st6_kaptal_esokabat"]},
]},

# 14 ----------------------------------------------------------------- Jó éjszakát!
# Goal: Emma is sleepy; she gets ready for bed, tells the wide-awake cat about her day, and both fall asleep.
{"id": "ch6_ejszaka", "beats": [
    {"t": "say", "place": "bedroom", "night": False, "props": [], "cast": [{"id": "emma", "x": 0.35, "act": "sad"}, {"id": "mama", "x": 0.72}],
     "lines": ["st6_emma_asit", M("Ideje lefeküdni, Emma!"), M("st6_mit_veszunk_fel")]},
    {"t": "drag", "place": "bedroom", "props": [], "cast": [{"id": "emma", "x": 0.75}], "lines": [E("A pizsamámat kérem!")], "prompt": "st6_add_ra_pizsamat",
     "items": ["haloing", "pizsama", "melegito"], "answer": "pizsama", "to": "emma", "reply": ["st6_pizsamaban"]},
    rep("st6_pizsamaban"),
    ask("Miben alszik Emma?", "Pizsamában alszik."),
    {"t": "say", "cast": [{"id": "emma", "x": 0.35}, {"id": "mama", "x": 0.72}], "lines": [M("Nézzük meg az esti listát!"), M("Mindent megcsináltunk?")]},
    find("st6_mit_mostunk_meg", "fog", ["fog", "haj", "kez", "lab"], "st6_fogmosas_volt"),
    {"t": "step", "cast": [{"id": "emma", "x": 0.35}, {"id": "mama", "x": 0.72}], "lines": ["Ez megvan! Írd a listára: fog!"], "step": {"t": "trace", "word": "fog"}},
    {"t": "step", "lines": [M("Megfésülködtél is."), "Rakd ki a listára: haj!"], "step": {"t": "spell", "words": ["haj"], "n": 1}},
    {"t": "say", "cast": [{"id": "emma", "x": 0.3}, {"id": "cica", "x": 0.7}], "lines": [C("Én még nem vagyok álmos!"), C("Mesélj a napodról, Emma!")]},
    find("st6_mi_kell_esoben", "gumicsizma", ["copf", "tornacipo", "gumicsizma", "fesu"], "st6_tocsogo", lines=[E("Reggel esett az eső.")]),
    find("st6_mit_kert_mama", "nyaklanc", ["penztarca", "nyaklanc", "ruzs", "kalap"], "st6_gyonyoru", lines=[E("Mama este bálba ment.")]),
    ask(C("Mit kért mama a bálra?"), "A nyakláncot kérte.", cast=[{"id": "emma", "x": 0.3}, {"id": "cica", "x": 0.7}]),
    {"t": "say", "cast": [{"id": "emma", "x": 0.25}, {"id": "papa", "x": 0.7, "act": "sleep"}], "lines": ["st6_papa_horkol", E("Pszt, cica! Papa alszik.")]},
    rep("Papa alszik."),
    {"t": "tap", "place": "bedroom", "night": False, "cast": [{"id": "emma", "x": 0.32}, {"id": "cica", "x": 0.66}], "props": [{"id": "lamp", "x": 0.86, "y": 0.42, "s": 0.2}],
     "lines": [C("Most már én is álmos vagyok.")], "prompt": "st_kapcsold", "target": "lamp",
     "then": {"night": True, "cast": {"emma": {"act": "sleep"}, "cica": {"act": "sleep"}}}, "reply": ["st6_emma_elalszik"]},
    rep("Jó éjszakát, cica!"),
    {"t": "reward", "lines": ["st6_kaptal_katica"]},
]},
]
