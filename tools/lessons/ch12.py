# Chapter 12 – "A városban", rewritten as connected stories (see README.md and ch1.py).
#
# New letters: Ü (lesson 3, "ül" on the bus seat) and G (lesson 4, "gomba" on the shopping list).
# Both come back later: jegy, gazda, fog, virág / fül, repülő.

E = lambda t: {"k": t, "who": "emma"}
P = lambda t: {"k": t, "who": "papa"}
M = lambda t: {"k": t, "who": "mama"}
C = lambda t: {"k": t, "who": "cica"}
W = lambda who, t: {"k": t, "who": who}


def rep(text, **kw):
    return {"t": "repeat", "lines": ["mondd", text], "clip": text, **kw}


def ask(q, a, **kw):
    return {"t": "ask", "lines": [q], "clip": a, **kw}


def pics(*ids):
    """Picture cards in a row, as the original find/meet beats place them."""
    n = len(ids)
    return [{"id": i, "x": (k + 0.5) / n, "sz": 0.56} for k, i in enumerate(ids)]


def find(place, order, answer, prompt, reply, lines=None, **kw):
    b = {"t": "find", "place": place, "props": [], "cast": pics(*order), "prompt": prompt, "answer": answer,
         "among": [i for i in order if i != answer], "reply": reply, **kw}
    if lines:
        b["lines"] = lines
    return b


def meet(place, ids, lines, **kw):
    return {"t": "meet", "place": place, "props": [], "cast": pics(*ids), "lines": lines,
            "prompt": "st_erintsd_meg", "who": list(ids), **kw}


def show(place, ids, lines, **kw):
    """Picture cards on screen while the narrator or a character talks about them (no tapping)."""
    return {"t": "say", "place": place, "props": [], "cast": pics(*ids), "lines": lines, **kw}


def trace(word, *lines):
    return {"t": "step", "lines": list(lines), "step": {"t": "trace", "word": word}}


def spell(words, *lines):
    return {"t": "step", "lines": list(lines), "step": {"t": "spell", "words": list(words), "n": len(words)}}


SORT_UTCA = {"t": "sort", "bins": [{"world": "varos", "icon": "haz", "items": ["jarda", "oszlop", "kemeny"]},
                                   {"world": "tanya", "icon": "tehen", "items": ["szamar", "cica", "tyuk"]}]}
SORT_VAROSNEZES = {"t": "sort", "bins": [{"world": "varos", "icon": "haz", "items": ["templom", "szobor", "muzeum"]},
                                         {"world": "tanya", "icon": "tehen", "items": ["szamar", "cica", "tyuk"]}]}

LESSONS = [
# 1 ------------------------------------------------------------------ Ki jön velünk?
# Goal: the whole family goes to town – write the list of who comes, and leave nobody out (the cat is missing at the end).
{"id": "ch12_csalad", "beats": [
    {"t": "say", "place": "gate", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "cica", "x": 0.72}],
     "lines": ["st12_varosba", E("Írjunk listát! Felírjuk, ki jön.")]},
    {"t": "say", "cast": [{"id": "emma", "x": 0.18}, {"id": "anya", "x": 0.52, "sz": 0.56}, {"id": "apa", "x": 0.82, "sz": 0.56}],
     "lines": ["st12_anya_apa"]},
    rep("Ők a szülők."),
    ask("Ki jön velünk?", "Anya és apa jön."),
    trace("anya", "Írd fel a listára: anya!"),
    spell(["apa"], "Apa is jön. Rakd ki: apa!"),
    {"t": "say", "place": "gate", "props": [{"id": "bejarati_ajto", "x": 0.7, "y": 0.55, "s": 0.4}], "cast": [{"id": "emma", "x": 0.25}],
     "lines": ["st12_kopp_kopp"]},
    show("gate", ["nagymama", "nagypapa", "nagyneni", "nagybacsi"], ["Emma kinyitja az ajtót.", "st12_jonnek_rokonok"]),
    find("gate", ["nagypapa", "nagymama", "szulok"], "nagymama", "q_nagymama", ["w_nagymama"],
         lines=["A nagymama ölelést kér Emmától."]),
    {"t": "pet", "place": "gate", "props": [], "cast": [{"id": "emma", "x": 0.25, "act": "happy"}, {"id": "nagymama", "x": 0.7, "sz": 0.6}],
     "lines": [], "prompt": "Öleld meg a nagymamát!", "who": "nagymama", "times": 1,
     "reply": [W("nagymama", "Szia, Emma! Én is jövök veletek!")]},
    rep("Szia, nagymama!"),
    {"t": "say", "cast": [{"id": "nover", "x": 0.4, "sz": 0.6}, {"id": "emma", "x": 0.75, "act": "happy"}],
     "lines": ["st12_kopp_kopp", W("nover", "w_en_vagyok"), "st12_unokanover"]},
    find("gate", ["nover", "ikrek", "fiutestver"], "ikrek", "Hol vannak az ikrek?", ["st12_ikrek_egyformak"],
         lines=["st12_testverek", "Az ikrek is szeretnének jönni."]),
    ask("Kik egyformák?", "Az ikrek egyformák."),
    {"t": "say", "place": "gate", "props": [], "cast": [{"id": "emma", "x": 0.5, "act": "surprised"}],
     "lines": [E("Mindenki itt van? Jaj, hol a cica?")]},
    {"t": "seek", "place": "gate", "cast": [], "props": [], "lines": ["A cica elbújt. Keresd meg!"],
     "spots": [{"e": "🪴", "x": 0.2, "y": 0.7, "s": 0.26}, {"e": "🧺", "x": 0.5, "y": 0.74, "s": 0.24, "hide": "cica"},
               {"e": "📦", "x": 0.8, "y": 0.72, "s": 0.26}], "order": ["cica"], "say": {"cica": "st_miau"}},
    ask("Ki jön még velünk?", "A cica is jön."),
    trace("cica", "Írd fel őt is a listára: cica!"),
    {"t": "say", "place": "gate", "props": [{"id": "csalad", "x": 0.5, "y": 0.5, "s": 0.5}], "cast": [],
     "lines": ["st12_az_egesz_csalad"]},
    rep("Itt az egész család!"),
    {"t": "reward", "lines": ["st12_kaptal_medal"]},
]},

# 2 ------------------------------------------------------------------ Az utcán
# Goal: walk with papa to the big square on the other side of the road, drawing a map of the way.
{"id": "ch12_utca", "beats": [
    {"t": "say", "place": "street", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "papa", "x": 0.7}],
     "lines": [P("st12_setalni_megyunk"), P("Átmegyünk a nagy térre. Rajzolunk térképet is!")]},
    show("street", ["varos", "utca", "emeletes_haz"], ["st12_ez_a_varos"]),
    rep("Ez a város."),
    trace("varos", "Kezdjük el a térképet! Most írd le: város!"),
    {"t": "say", "place": "street", "props": [], "cast": [{"id": "emma", "x": 0.3}, {"id": "papa", "x": 0.7}],
     "lines": [P("st12_jardan_setalunk")]},
    ask("Hol sétálunk?", "A járdán sétálunk."),
    find("street", ["gyalogos", "epulet", "kemeny"], "gyalogos", "q_gyalogos", ["st12_gyalogos_jardan"],
         lines=["Más is sétál a járdán. Ő a gyalogos."]),
    {"t": "say", "place": "street", "props": [{"id": "jelzolampa", "x": 0.55, "y": 0.45, "s": 0.34}],
     "cast": [{"id": "emma", "x": 0.22}, {"id": "papa", "x": 0.85}], "lines": ["A tér az út másik oldalán van.", P("st12_piros_allj")]},
    ask("Milyen színű a lámpa?", "Piros a lámpa."),
    {"t": "tap", "place": "street", "cast": [{"id": "emma", "x": 0.22}, {"id": "papa", "x": 0.85}],
     "props": [{"id": "jelzolampa", "x": 0.55, "y": 0.45, "s": 0.34}], "lines": ["st12_varunk"], "prompt": "st12_zold_lett",
     "target": "jelzolampa", "reply": [P("st12_balra_jobbra"), "st12_atmegyunk"]},
    rep("st12_atmegyunk"),
    find("street", ["utjelzo_tabla", "jelzolampa", "utcai_lampa"], "jelzolampa", "q_jelzolampa", ["st12_lampa_mondja"],
         lines=["Átértünk! Rajzoljuk rá a térképre a jelzőlámpát is!"]),
    spell(["lampa"], "Írd mellé a térképre: lámpa!"),
    {"t": "ask", "place": "street", "props": [], "cast": pics("kemeny"), "lines": ["st12_nezz_fel"], "clip": "Egy kéményt látok."},
    {"t": "say", "place": "street", "props": [], "cast": [{"id": "emma", "x": 0.3}, {"id": "papa", "x": 0.7, "act": "surprised"}],
     "lines": [P("Jaj! A térképre tanyasi képek is kerültek."), P("Mi való a városba? Mi való a tanyára?")]},
    SORT_UTCA,
    trace("ut", "Már csak az út hiányzik a térképről. Most írd le: út!"),
    {"t": "say", "place": "street", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "papa", "x": 0.7, "act": "happy"}],
     "lines": [P("Kész a térkép, és itt a nagy tér!")]},
    rep("Szép nagy a város!"),
    {"t": "reward", "lines": ["st12_kaptal_karora"]},
]},

# 3 ------------------------------------------------------------------ Busszal megyünk
# Goal: take the bus to the harbour to see the ships, and tell papa about it on a postcard.
{"id": "ch12_busz", "beats": [
    {"t": "say", "place": "street", "props": [{"id": "buszmegallo", "x": 0.62, "y": 0.5, "s": 0.4}],
     "cast": [{"id": "emma", "x": 0.22}, {"id": "mama", "x": 0.86, "sz": 0.8}],
     "lines": [M("Ma a kikötőbe megyünk, hajókat nézni!"), "st12_buszmegalloban"]},
    ask("Mire várunk?", "A buszra várunk."),
    {"t": "say", "place": "street", "props": [{"id": "busz", "x": 0.55, "y": 0.55, "s": 0.5}],
     "cast": [{"id": "emma", "x": 0.15, "act": "surprised"}, {"id": "mama", "x": 0.9, "sz": 0.8}],
     "lines": [M("st12_siess"), "st12_felszallunk"]},
    trace("busz", "Jegyet veszünk. Írd rá a jegyre: busz!"),
    find("street", ["utas", "gyalogos", "vezeto"], "vezeto", "st12_ki_vezeti", ["st12_vezeto_vezet"],
         lines=["Kinek adjuk oda a jegyet?"]),
    rep("A vezető vezeti a buszt."),
    {"t": "step", "lines": ["Mi is leülünk. Az ülésre ki van írva: ül."], "step": {"t": "letter", "l": "ü", "word": "ul"}},
    show("farm", ["falu", "videki_haz", "gyar", "hid"], ["Elindul a busz. Kimegyünk a városból.", "st12_varoson_kivul"]),
    {"t": "ask", "place": "farm", "props": [], "cast": pics("hid"), "lines": ["st12_mit_latsz_ablakbol"], "clip": "Egy hidat látok."},
    {"t": "say", "place": "street", "props": [], "cast": pics("benzinkut", "autoszerelo"),
     "lines": ["A busz megáll egy kicsit.", "st12_benzinkut"]},
    ask("Ki javítja meg az autót?", "Az autószerelő javítja meg."),
    {"t": "tap", "place": "beach", "cast": [{"id": "emma", "x": 0.2, "act": "happy"}, {"id": "mama", "x": 0.88, "sz": 0.8}],
     "props": [{"id": "csengo", "x": 0.55, "y": 0.5, "s": 0.26}],
     "lines": [M("Ott a kikötő! Szóljunk a vezetőnek!")], "prompt": "Nyomd meg a csengőt!", "target": "csengo",
     "reply": ["st12_leszallunk"]},
    rep("st12_leszallunk"),
    rep("st12_kikoto"),
    {"t": "say", "place": "beach", "props": [], "cast": [{"id": "emma", "x": 0.25, "act": "happy"}, {"id": "tengeresz", "x": 0.7, "sz": 0.6}],
     "lines": [W("tengeresz", "Szia! Indul a hajónk. Integess a kapitánynak!")]},
    find("beach", ["tengeresz", "kapitany", "kikoto"], "kapitany", "q_kapitany", ["st12_kapitany_hajo"]),
    ask("Ki vezeti a hajót?", "A kapitány vezeti a hajót."),
    {"t": "say", "place": "beach", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "mama", "x": 0.7}],
     "lines": [E("Írjunk képeslapot papának!")]},
    spell(["busz", "hajo"], "Mivel jöttünk? És mit láttunk?", "Rakd ki a képeslapra: busz, hajó!"),
    {"t": "reward", "lines": ["st12_kaptal_kabat"]},
]},

# 4 ------------------------------------------------------------------ Vásárolunk
# Goal: mama cooks soup – write the shopping list and buy everything on it.
{"id": "ch12_bolt", "beats": [
    {"t": "say", "place": "street", "props": [], "cast": [{"id": "mama", "x": 0.3}, {"id": "emma", "x": 0.7, "act": "happy"}],
     "lines": [M("st12_vasarolni"), M("Levest főzünk. Írjunk listát!")]},
    trace("tej", M("Tej kell. Írd fel a listára: tej!")),
    {"t": "step", "lines": [M("És gomba kell a levesbe. Azt is felírjuk.")], "step": {"t": "letter", "l": "g", "word": "gomba"}},
    find("street", ["kirakat", "elelmiszerbolt", "aruhaz"], "elelmiszerbolt", "st12_melyik_bolt", ["Az élelmiszerboltba! Ott van tej és gomba."],
         lines=[M("Tejet és gombát az élelmiszerboltban kapunk.")],
         cast=[{"id": "mama", "x": 0.12, "sz": 0.5}] + pics("kirakat", "elelmiszerbolt", "aruhaz")),
    ask("Hova megyünk?", "A boltba megyünk."),
    {"t": "say", "place": "shop", "props": [], "cast": [{"id": "boltos", "x": 0.25, "sz": 0.6}, {"id": "emma", "x": 0.6}, {"id": "mama", "x": 0.85}],
     "lines": ["st12_a_boltban", W("boltos", "st12_jo_napot")]},
    rep("st12_jo_napot"),
    {"t": "drag", "place": "shop", "props": [], "cast": [{"id": "bevasarlokocsi", "x": 0.75, "sz": 0.6}],
     "lines": ["Mi az első a listán?"], "prompt": "st12_tedd_kocsiba", "items": ["tej", "ko", "csiga"], "answer": "tej",
     "to": "bevasarlokocsi", "reply": ["st12_tej_kocsiban"]},
    find("shop", ["kenyer", "gomba", "konyv"], "gomba", "Melyik a gomba?", ["Ez a gomba. Betesszük a kocsiba."],
         lines=["A listán gomba is van."]),
    ask("Mit vettünk a boltban?", "Tejet és gombát vettünk."),
    {"t": "say", "place": "market", "props": [], "cast": [{"id": "emma", "x": 0.35}, {"id": "mama", "x": 0.72}],
     "lines": ["st12_piacter", M("A leveshez kenyér is kell.")]},
    spell(["kenyer"], "Írjuk fel ezt is a listára. Rakd ki: kenyér!"),
    find("market", ["viragbolt", "pekseg", "konyvesbolt"], "pekseg", "st12_hol_kenyer", ["st12_peksegben"]),
    ask("Mit kérsz a pékségben?", "Kenyeret kérek."),
    rep("Köszönjük szépen!"),
    find("market", ["hentes", "cukraszda", "viragbolt"], "cukraszda", "st12_hol_torta", ["st12_cukraszdaban"],
         lines=["Holnap jön a nagymama. Vegyünk neki tortát!"]),
    find("market", ["konyvesbolt", "hentes", "pekseg"], "konyvesbolt", "st12_hol_mesekonyv", ["st12_konyvesboltban"],
         lines=["Emma sokat segített. Kap egy mesekönyvet!"]),
    {"t": "say", "place": "street", "props": [], "cast": [{"id": "emma", "x": 0.35, "act": "happy"}, {"id": "mama", "x": 0.72}],
     "lines": ["Minden megvan, ami a listán volt.", "st12_emma_viszi"]},
    rep("Emma viszi a táskát."),
    {"t": "reward", "lines": ["st12_kaptal_taska"]},
]},

# 5 ------------------------------------------------------------------ Levél nagymamának
# Goal: send grandma the drawing in a letter – get it ready, take it to the post office, and she receives it.
{"id": "ch12_posta", "beats": [
    {"t": "say", "place": "desk", "props": [{"id": "boritek", "x": 0.5, "y": 0.5, "s": 0.3}],
     "cast": [{"id": "emma", "x": 0.2, "act": "happy"}, {"id": "mama", "x": 0.85}], "lines": ["st12_level_nagymamanak"]},
    trace("emma", "Tudja majd nagymama, ki rajzolta?", "Írd alá a képet: Emma!"),
    {"t": "say", "lines": [M("Tegyünk bele fényképet is!"), M("st12_fodraszhoz")]},
    {"t": "say", "place": "shop", "props": [], "cast": [{"id": "fodrasz", "x": 0.3, "sz": 0.6}, {"id": "emma", "x": 0.72, "act": "happy"}],
     "lines": ["st12_fodrasz_fesul"]},
    ask("Ki fésüli meg Emma haját?", "A fodrász fésüli meg."),
    {"t": "say", "place": "shop", "props": [], "cast": [{"id": "fenykepesz", "x": 0.3, "sz": 0.6}, {"id": "emma", "x": 0.72, "act": "happy"}],
     "lines": ["Szép lett a haja. Jöhet a fénykép!", "st12_mosolyogj"]},
    rep("Mosolyogj!"),
    {"t": "say", "place": "street", "props": [{"id": "boritek", "x": 0.5, "y": 0.7, "s": 0.24}],
     "cast": [{"id": "emma", "x": 0.25, "act": "sad"}, {"id": "mama", "x": 0.8}],
     "lines": ["Jaj! A boríték leesett a földre.", "Elszakadt. Rakd össze!"]},
    {"t": "puzzle", "pic": "pz_ch12_posta", "name": "boritek"},
    ask("Mi szakadt el?", "A boríték szakadt el."),
    {"t": "say", "place": "street", "props": [], "cast": [{"id": "neni", "x": 0.2, "sz": 0.6}, {"id": "bacsi", "x": 0.5, "sz": 0.6}, {"id": "szomszed", "x": 0.8, "sz": 0.6}],
     "lines": ["st12_postara", "st12_szomszed_koszon", W("neni", "st12_jo_napot")]},
    rep("st12_jo_napot"),
    {"t": "ask", "lines": [W("neni", "Hova mész, Emma?")], "clip": "A postára megyek."},
    show("street", ["posta"], ["Megjöttünk. De mi van a táblára írva?"]),
    spell(["posta"], "A tábláról leestek a betűk. Rakd vissza: posta!"),
    {"t": "say", "place": "street", "props": [], "cast": [{"id": "postas", "x": 0.25, "sz": 0.6}, {"id": "emma", "x": 0.7}],
     "lines": [W("postas", "Köszönöm! Én vagyok a postás. Levelet hoztál?")]},
    {"t": "drag", "place": "street", "props": [], "cast": [{"id": "postalada", "x": 0.75, "sz": 0.5}], "lines": [],
     "prompt": "st12_dobd_be", "items": ["labda", "boritek", "alma"], "answer": "boritek", "to": "postalada",
     "reply": ["st12_postas_viszi"]},
    ask("Ki viszi el a levelet?", "A postás viszi el."),
    {"t": "say", "place": "hall", "props": [{"id": "boritek", "x": 0.75, "y": 0.45, "s": 0.2}],
     "cast": [{"id": "nagymama", "x": 0.4, "sz": 0.6}],
     "lines": ["Nagymama megkapta a levelet.", W("nagymama", "Jaj, de szép! Köszönöm, Emma!")]},
    rep("Szeretlek, nagymama!"),
    {"t": "reward", "lines": ["st12_kaptal_copfgumi"]},
]},

# 6 ------------------------------------------------------------------ Ki mit csinál?
# Goal: the new house is not finished – find the worker for each missing job until it is ready.
{"id": "ch12_dolgozok", "beats": [
    {"t": "say", "place": "street", "props": [], "cast": [{"id": "emma", "x": 0.3}, {"id": "cica", "x": 0.7}],
     "lines": ["st12_uj_hazat_epitenek", C("De még nincs kész! Ki segít?")]},
    show("street", ["ember", "ferfi", "no"], ["st12_sok_ember_dolgozik"]),
    rep("Sok ember dolgozik."),
    {"t": "say", "place": "street", "props": [], "cast": [{"id": "emma", "x": 0.2}, {"id": "tegla", "x": 0.6, "sz": 0.56}],
     "lines": ["A fal téglából épül.", "De még nincs kifestve."]},
    find("street", ["asztalos", "festo", "vizszerelo"], "festo", "st12_ki_festi", ["st12_festo_fest"]),
    ask("Mit csinál a festő?", "A festő falat fest."),
    trace("fal", "Emma felírja a táblára, mi van kész.", "Írd fel: fal!"),
    find("street", ["vizszerelo", "asztalos", "festo"], "asztalos", "st12_ki_csinal_asztalt", ["st12_asztalos_asztal"],
         lines=["A házban még nincs asztal."]),
    find("street", ["festo", "vizszerelo", "asztalos"], "vizszerelo", "st12_ki_javitja_csapot", ["st12_vizszerelo_javit"],
         lines=["Jaj! A fürdőszobában csöpög a csap."]),
    rep("st12_vizszerelo_javit"),
    ask("Ki csinálta az asztalt?", "Az asztalos csinálta."),
    trace("haz", "Minden kész! Írd fel a táblára: ház!"),
    {"t": "say", "place": "park", "props": [], "cast": pics("kertesz", "gazda"),
     "lines": ["A ház mellett kert is van.", "st12_kertesz_gazda"]},
    find("market", ["kertesz", "gazda", "festo"], "gazda", "st12_ki_hoz_zoldseget", ["st12_gazda_hoz"],
         lines=["A munkások megéheztek. Zöldség kell az ebédhez."]),
    ask("Mit hoz a gazda?", "Zöldséget hoz."),
    spell(["gazda"], "A gazda ládájára ráírjuk, kié.", "Rakd ki: gazda!"),
    {"t": "say", "place": "street", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "cica", "x": 0.7, "act": "happy"}],
     "lines": [C("Kész az új ház! Mindenki segített.")]},
    rep("Köszönjük a munkát!"),
    {"t": "reward", "lines": ["st12_kaptal_baret"]},
]},

# 7 ------------------------------------------------------------------ Segítség, a cica!
# Goal: the cat is stuck up the tree – get help, bring it down, thank the hero.
{"id": "ch12_tuzoltok", "beats": [
    {"t": "say", "place": "park", "props": [{"id": "fa", "x": 0.62, "y": 0.42, "s": 0.62}],
     "cast": [{"id": "emma", "x": 0.2, "act": "scared"}, {"id": "cica", "x": 0.62, "dy": -0.42, "sz": 0.4, "act": "scared"}],
     "lines": ["st12_cica_fan", "st12_segitseg"]},
    rep("st12_segitseg"),
    ask("Hol van a cica?", "A cica a fán van."),
    find("park", ["rendor", "tuzolto", "postas"], "tuzolto", "st12_ki_hoz_letrat", ["st12_jon_tuzolto"]),
    {"t": "say", "place": "park", "props": [{"id": "tuzoltoauto", "x": 0.7, "y": 0.62, "s": 0.4}],
     "cast": [{"id": "tuzolto", "x": 0.3, "sz": 0.6}, {"id": "cica", "x": 0.5, "sz": 0.4, "act": "happy"}],
     "lines": ["st12_lehozta", "st12_igazi_hos"]},
    ask("Ki hozta le a cicát?", "A tűzoltó hozta le."),
    {"t": "pet", "place": "park", "props": [], "cast": [{"id": "cica", "x": 0.5, "act": "sad"}], "lines": ["st12_cica_ijedt"],
     "prompt": "st12_simogasd", "who": "cica", "times": 3, "reply": ["st12_mar_nem_fel"]},
    rep("Már nem fél a cica."),
    {"t": "say", "place": "park", "props": [], "cast": [{"id": "emma", "x": 0.25, "act": "happy"}, {"id": "tuzolto", "x": 0.7, "sz": 0.6}],
     "lines": [E("Köszönöm szépen! Rajzolok neked egy érmet.")]},
    trace("hos", "Írd rá az éremre: hős!"),
    {"t": "say", "lines": [W("tuzolto", "Köszönöm az érmet! Tudod, hol lakunk?")]},
    find("street", ["tuzoltosag", "rendorseg", "posta"], "tuzoltosag", "st12_hol_laknak_tuzoltok", ["st12_tuzoltosag_piros"]),
    {"t": "ask", "place": "street", "props": [], "cast": [{"id": "emma", "x": 0.25}, {"id": "tuzolto", "x": 0.7, "sz": 0.6}],
     "lines": [W("tuzolto", "Ha tűz van, mi jövünk."), "Ki oltja el a tüzet?"], "clip": "A tűzoltó oltja el."},
    {"t": "say", "place": "street", "props": [], "cast": [{"id": "rendor", "x": 0.25, "sz": 0.6}, {"id": "emma", "x": 0.6}, {"id": "cica", "x": 0.85}],
     "lines": ["Hazafelé a rendőr megállítja az autókat.", "st12_rendor_vigyaz"]},
    rep("st12_rendor_vigyaz"),
    {"t": "say", "place": "park", "props": [{"id": "fa", "x": 0.62, "y": 0.42, "s": 0.62}],
     "cast": [{"id": "emma", "x": 0.2}, {"id": "cica", "x": 0.42, "sz": 0.5, "act": "happy"}],
     "lines": [C("Többet nem mászom fel. Miau!"), E("Teszünk a fára egy táblát, hogy ne felejtsd el!")]},
    spell(["fa", "cica"], "Rakd ki a táblára: fa, cica!"),
    {"t": "reward", "lines": ["st12_kaptal_sisak"]},
]},

# 8 ------------------------------------------------------------------ Az orvosnál
# Goal: the cat has a cold – take it to the doctor, fetch the medicine, and it gets well.
{"id": "ch12_orvos", "beats": [
    {"t": "say", "place": "bedroom", "props": [], "cast": [{"id": "emma", "x": 0.25}, {"id": "cica", "x": 0.65, "act": "sad"}],
     "lines": ["st12_hapci", E("Szegény cica! Segítünk neked.")]},
    ask("Mi baja a cicának?", "A cica megfázott."),
    {"t": "say", "lines": ["st12_orvoshoz_megyunk"]},
    rep("Elvisszük az orvoshoz."),
    find("street", ["gyogyszertar", "posta", "korhaz"], "korhaz", "Melyik házban van az orvos?", ["w_korhaz"]),
    {"t": "say", "place": "clinic", "props": [], "cast": pics("orvos", "apolono"), "lines": ["Bemegyünk a kórházba.", "st12_orvosnal"]},
    {"t": "ask", "place": "clinic", "props": [], "cast": [{"id": "orvos", "x": 0.3, "sz": 0.6}, {"id": "cica", "x": 0.72, "act": "sad"}],
     "lines": [W("orvos", "Jó napot! Ki a beteg?")], "clip": "A cica beteg."},
    trace("ful", W("orvos", "Megnézem a cica fülét."), "Az orvos felírja a lapra: fül. Írd le te is!"),
    {"t": "say", "lines": [W("orvos", "Piros a füle. Megfázott."), W("orvos", "st12_kap_gyogyszert")]},
    spell(["orvos"], "Az orvos receptet ír. Alá kell írni.", "Rakd ki: orvos!"),
    {"t": "say", "place": "clinic", "props": [], "cast": [{"id": "fogorvos", "x": 0.3, "sz": 0.6}, {"id": "emma", "x": 0.72, "act": "happy"}],
     "lines": ["Ha már itt vagyunk, Emma is sorra kerül.", "st12_fogorvos"]},
    find("clinic", ["apolono", "fogorvos", "orvos"], "fogorvos", "st12_ki_nezi_fogat", ["st12_tiszta_fog"]),
    trace("fog", "A fogorvos matricát ad Emmának. Most írd le: fog!"),
    rep("Szép tiszta a fogam!"),
    find("street", ["korhaz", "gyogyszertar", "posta"], "gyogyszertar", "st12_hol_gyogyszer", ["st12_gyogyszertarban"],
         lines=["Nálunk van a recept. Kell a cica gyógyszere."]),
    {"t": "drag", "place": "bedroom", "props": [], "cast": [{"id": "emma", "x": 0.22}, {"id": "cica", "x": 0.7, "act": "sad"}],
     "lines": ["Itthon vagyunk. A cica beveszi a gyógyszert."], "prompt": "Add oda a cicának a gyógyszert!",
     "items": ["labda", "gyogyszer", "ko"], "answer": "gyogyszer", "to": "cica",
     "then": {"cast": {"cica": {"act": "happy"}}}, "reply": [C("Fúj! De már jobban vagyok.")]},
    ask("Mit kapott a cica?", "Gyógyszert kapott."),
    {"t": "pet", "place": "bedroom", "props": [], "cast": [{"id": "cica", "x": 0.5, "act": "sleep"}], "lines": ["A cica pihen az ágyban."],
     "prompt": "st12_simogasd", "who": "cica", "times": 3, "then": {"cast": {"cica": {"act": "happy"}}}, "reply": ["st12_cica_meggyogyult"]},
    rep("A cica meggyógyult!"),
    {"t": "reward", "lines": ["st12_kaptal_sztetoszkop"]},
]},

# 9 ------------------------------------------------------------------ Este a színházban
# Goal: an evening at the theatre with the cat (who needs a ticket), then dinner.
{"id": "ch12_szinhaz", "beats": [
    {"t": "say", "place": "bedroom", "night": False, "props": [],
     "cast": [{"id": "emma", "x": 0.25, "act": "happy"}, {"id": "mama", "x": 0.55}, {"id": "cica", "x": 0.85}],
     "lines": [M("st12_este_szinhaz"), C("Én is megyek! De nekem nincs jegyem.")]},
    trace("jegy", "Rajzolj jegyet a cicának! Most írd le: jegy!"),
    show("street", ["mozi", "szalloda", "etterem"], ["st12_esti_varos"], night=True),
    find("street", ["mozi", "etterem", "szinhaz"], "szinhaz", "st12_hova_megyunk", ["st12_megjottunk"], night=True),
    ask("Hova megyünk ma este?", "A színházba megyünk.", night=True),
    {"t": "say", "place": "ballroom_c", "night": False, "props": [], "cast": pics("szinesz", "szineszno", "enekes"),
     "lines": ["Leülünk a helyünkre. Pszt!", "Jön a színész, a színésznő és az énekes."]},
    rep("st12_kezdodik"),
    find("ballroom_c", ["bohoc", "balett_tancos", "zenesz"], "balett_tancos", "st12_ki_tancol", ["st12_balett_forog"],
         lines=["Jön a bohóc és a zenész is. Megszólal a zene."]),
    ask("Mit csinál a balett-táncos?", "Forog és táncol."),
    {"t": "say", "place": "ballroom_c", "props": [], "cast": [{"id": "emma", "x": 0.25, "act": "happy"}, {"id": "mama", "x": 0.55, "act": "happy"}, {"id": "cica", "x": 0.85, "act": "happy"}],
     "lines": ["Vége az előadásnak."]},
    {"t": "step", "lines": ["st12_bravo_taps"], "step": {"t": "clap", "words": ["mozi", "bohoc", "jegy"], "n": 2}},
    rep("Bravó!"),
    {"t": "say", "place": "dining", "props": [], "cast": [{"id": "pincer", "x": 0.2, "sz": 0.6}, {"id": "emma", "x": 0.55}, {"id": "mama", "x": 0.85}],
     "lines": ["st12_etteremben"]},
    {"t": "ask", "lines": [W("pincer", "Jó estét! Mit kérsz, Emma?")], "clip": "Két tojást kérek."},
    spell(["tojas"], "A pincér felírja a füzetébe.", "Rakd ki: tojás!"),
    {"t": "count", "place": "dining", "props": [], "cast": [{"id": "pincer", "x": 0.2, "sz": 0.6}, {"id": "emma", "x": 0.7}],
     "lines": [W("pincer", "Máris hozom! Két tojás.")], "prompt": "st_tedd_tanyerra", "item": "tojas", "to": "emma", "n": 2,
     "then": {"cast": {"emma": {"act": "eat"}}}, "reply": [E("Köszönöm szépen!")]},
    {"t": "say", "place": "dining", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "mama", "x": 0.7}],
     "lines": [M("Jóllaktunk. Milyen volt a színház?")]},
    rep("Szép este volt!"),
    {"t": "reward", "lines": ["st12_kaptal_szinhazi"]},
]},

# 10 ----------------------------------------------------------------- Városnézés
# Goal: a sightseeing tour with papa – one photo at every stop for mama, and all photos get home.
{"id": "ch12_varosnezes", "beats": [
    {"t": "say", "place": "street", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "papa", "x": 0.7}],
     "lines": [P("st12_nezzuk_meg"), P("Mindenhol csinálunk egy fényképet mamának!")]},
    show("street", ["templom", "szobor", "zaszlo"], ["Az első megálló a nagy tér.", "st12_a_tereken"]),
    rep("A téren templom van."),
    {"t": "ask", "place": "street", "props": [], "cast": pics("szobor"), "lines": ["Mit fényképezünk le? Mit látsz?"], "clip": "Egy szobrot látok."},
    spell(["szobor"], "Papa felírja a kép alá, mi van rajta.", "Rakd ki: szobor!"),
    {"t": "say", "place": "hall", "props": [], "cast": pics("muzeum", "konyvtar"), "lines": ["Megyünk tovább.", "st12_muzeum_konyvtar"]},
    find("hall", ["muzeum", "konyvtar", "templom"], "konyvtar", "st12_hol_sok_konyv", ["st12_konyvtarban"],
         lines=["Emma mesekönyvet szeretne nézni."]),
    {"t": "say", "place": "station", "props": [], "cast": pics("allomas", "pilota"), "lines": ["st12_repulo_fent"]},
    ask("Ki vezeti a repülőt?", "A pilóta vezeti."),
    trace("repulo", "Túl gyors, nem tudjuk lefényképezni!", "Emma lerajzolja. Írd alá: repülő!"),
    show("zoo", ["allatkert", "allatkerti_or"], ["Az utolsó megálló az állatkert.", "st12_allatkerti_or"]),
    find("zoo", ["pilota", "allatkerti_or", "kapitany"], "allatkerti_or", "st12_ki_eteti_allatokat", ["st12_or_etet"],
         lines=["Az állatok éhesek. Lefényképezzük, amikor esznek!"]),
    rep("Az állatkerti őr eteti az állatokat."),
    {"t": "say", "place": "zoo", "props": [], "cast": [{"id": "emma", "x": 0.3}, {"id": "papa", "x": 0.7, "act": "surprised"}],
     "lines": [P("Jaj! Kiestek a képek a táskámból."), P("Összekeveredtek a tanyasi képekkel. Segíts!")]},
    SORT_VAROSNEZES,
    ask("Hol van a templom és a múzeum?", "A városban van."),
    {"t": "say", "place": "street", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "papa", "x": 0.7, "act": "happy"}],
     "lines": [P("Megvan minden kép! Mama örülni fog.")]},
    rep("Szép a mi városunk!"),
    {"t": "reward", "lines": ["st12_kaptal_legyezo"]},
]},

# 11 ----------------------------------------------------------------- Új barátok
# Goal: Emma wants to play at the playground but knows nobody – she finds a friend.
{"id": "ch12_jatszoter", "beats": [
    {"t": "say", "place": "street", "props": [], "cast": [{"id": "emma", "x": 0.25}, {"id": "cica", "x": 0.5}, {"id": "papa", "x": 0.78}],
     "lines": [E("Papa, menjünk a játszótérre!"), P("Jó! Ott van az iskola mögött.")]},
    show("street", ["iskola", "ovoda"], ["st12_iskola_mellett"]),
    {"t": "say", "place": "street", "props": [], "cast": pics("tanar", "ovono"), "lines": ["st12_tanar_ovono"]},
    ask("Ki vigyáz a gyerekekre az óvodában?", "Az óvónő vigyáz rájuk."),
    {"t": "say", "place": "park", "props": [{"id": "jatszoter", "x": 0.5, "y": 0.5, "s": 0.55}], "cast": [], "lines": ["st12_jatszoter"]},
    rep("Itt a játszótér!"),
    show("park", ["gyerekek", "kisfiu", "kislany"], ["st12_sok_gyerek", "De Emma még nem ismer senkit."]),
    find("park", ["kisfiu", "kislany", "gyerekek"], "kislany", "q_kislany", ["st12_kislany_hintazik"],
         lines=["Emma barátot keres. Ott egy kislány!"]),
    ask("Mit csinál a kislány?", "A kislány hintázik."),
    {"t": "say", "place": "park", "props": [], "cast": [{"id": "emma", "x": 0.25, "act": "happy"}, {"id": "kislany", "x": 0.7, "sz": 0.6}],
     "lines": [E("st12_szia_jatszunk"), W("kislany", "Szia! Jó, rajzoljunk krétával!")]},
    rep("Játszunk együtt?"),
    trace("hinta", "A kislány lerajzolja a hintát.", "Írd mellé krétával: hinta!"),
    {"t": "say", "lines": [W("kislany", "Most bújócskázzunk! A cicád is játszik?")]},
    {"t": "seek", "place": "park", "cast": [], "props": [], "lines": ["A cica már el is bújt. Hol van?"],
     "spots": [{"e": "🌳", "x": 0.2, "y": 0.62, "s": 0.32, "hide": "cica"}, {"e": "🪣", "x": 0.5, "y": 0.78, "s": 0.2},
               {"e": "🌷", "x": 0.8, "y": 0.72, "s": 0.24}], "order": ["cica"], "say": {"cica": "st_miau"}},
    ask("Hol volt a cica?", "A fa mögött volt."),
    find("park", ["barat", "baratno", "fiu"], "baratno", "q_baratno", ["st12_baratno_kez"],
         lines=["Emmának már van egy új barátnője."]),
    spell(["barat"], "Emma is ír krétával a járdára.", "Rakd ki: barát!"),
    rep("Barátok vagyunk!"),
    {"t": "reward", "lines": ["st12_kaptal_lakkcipo"]},
]},

# 12 ----------------------------------------------------------------- Sport a városban
# Goal: watch the match with papa and cheer our team until it wins.
{"id": "ch12_meccs", "beats": [
    {"t": "say", "place": "park", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "papa", "x": 0.7}],
     "lines": [P("st12_meccs"), E("Kik játszanak, papa?")]},
    show("park", ["csapat", "jatekos", "kapus"], ["st12_ket_csapat"]),
    ask("Hány csapat játszik?", "Két csapat játszik."),
    trace("csapat", "Szurkolunk a csapatnak! Csinálunk zászlót.", "Írd rá a zászlóra: csapat!"),
    rep("Hajrá, csapat!"),
    {"t": "tap", "place": "park", "props": [{"id": "labda", "x": 0.55, "y": 0.65, "s": 0.18}],
     "cast": [{"id": "jatekos", "x": 0.25, "sz": 0.6}, {"id": "kapus", "x": 0.82, "sz": 0.6}],
     "lines": ["A játékos a labdához fut."], "prompt": "Érintsd meg a labdát! Rúgd kapura!", "target": "labda", "reply": ["st12_gol"]},
    rep("Gól!"),
    find("park", ["jatekos", "kapus", "csapat"], "kapus", "st12_ki_fogja", ["st12_kapus_fog"],
         lines=["Most a másik csapat rúgja a labdát."]),
    ask("Mit csinál a kapus?", "Megfogja a labdát."),
    spell(["kapus"], "Ügyes volt a kapus! Emma lerajzolja.", "Rakd ki a rajz alá: kapus!"),
    {"t": "say", "place": "beach", "props": [], "cast": pics("uszoda", "uszomester"),
     "lines": ["Szünet van. A játékosok pihennek.", "Emma is sportolni szeretne. Papa megmutatja, hol lehet.", "st12_uszoda"]},
    {"t": "say", "place": "snow", "props": [], "cast": [{"id": "emma", "x": 0.5, "act": "happy"}], "lines": ["st12_korcsolyazik"]},
    ask("Mit csinálunk télen?", "Télen korcsolyázunk."),
    {"t": "say", "place": "park", "props": [{"id": "zaszlo", "x": 0.5, "y": 0.45, "s": 0.3}], "cast": [{"id": "emma", "x": 0.2, "act": "happy"}],
     "lines": ["Újra kezdődik a játék. Még egy gól!", "Vége a meccsnek.", "st12_gyoztunk"]},
    rep("Győztünk!"),
    {"t": "say", "place": "park", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "papa", "x": 0.7, "act": "happy"}],
     "lines": [P("Szépen szurkoltál. Kapsz egy kirakót a csapatról!")]},
    {"t": "puzzle", "pic": "pz_ch12_meccs", "name": "csapat"},
    {"t": "reward", "lines": ["st12_kaptal_sal"]},
]},

# 13 ----------------------------------------------------------------- Hazafelé · Emlékszel?
# Goal: tired after the day in town, go home by bus – but first get flowers for mama and give them to her.
{"id": "ch12_hazafele", "beats": [
    {"t": "say", "place": "street", "night": True, "props": [], "cast": [{"id": "emma", "x": 0.35, "act": "sleep"}, {"id": "papa", "x": 0.72}],
     "lines": ["st12_faradt", P("Hazamegyünk. De előbb vegyünk virágot mamának!")]},
    find("market", ["viragbolt", "cukraszda", "pekseg"], "viragbolt", "st12_hol_virag", ["st12_viragbolt"], night=True),
    spell(["mama"], "A csokorra kis kártya kerül.", "Rakd ki, kinek visszük: mama!"),
    ask("Kinek visszük a virágot?", "Mamának visszük.", night=True),
    find("street", ["buszmegallo", "benzinkut", "posta"], "buszmegallo", "st12_hol_varunk_buszra", ["st12_buszra_varunk"],
         lines=["Most gyerünk a buszhoz!"], night=True),
    {"t": "say", "place": "street", "night": True, "props": [{"id": "buszmegallo", "x": 0.62, "y": 0.5, "s": 0.4}],
     "cast": [{"id": "emma", "x": 0.22}, {"id": "papa", "x": 0.88}],
     "lines": [P("Amíg várunk, játsszunk! Emlékszel a mai napra?")]},
    find("street", ["festo", "tuzolto", "pincer"], "tuzolto", "st12_ki_mentette", ["st12_lehozta"], night=True),
    {"t": "ask", "place": "street", "night": True, "props": [{"id": "buszmegallo", "x": 0.62, "y": 0.5, "s": 0.4}],
     "cast": [{"id": "emma", "x": 0.22}, {"id": "papa", "x": 0.88}], "lines": [P("Ki vezeti a buszt?")], "clip": "A vezető vezeti."},
    {"t": "ask", "lines": [P("És hol kapunk kenyeret?")], "clip": "A pékségben kapunk."},
    {"t": "say", "place": "street", "night": True, "props": [{"id": "busz", "x": 0.55, "y": 0.55, "s": 0.5}],
     "cast": [{"id": "emma", "x": 0.15, "act": "happy"}, {"id": "papa", "x": 0.9}],
     "lines": [P("Ügyes vagy! Nézd, megjött a busz!")]},
    rep("st12_felszallunk"),
    {"t": "say", "place": "street", "night": True, "props": [{"id": "emeletes_haz", "x": 0.5, "y": 0.45, "s": 0.6}], "cast": [],
     "lines": ["st12_felmegyunk"]},
    {"t": "drag", "place": "bedroom", "night": False, "props": [], "cast": [{"id": "emma", "x": 0.22}, {"id": "mama", "x": 0.72}],
     "lines": [M("Sziasztok! Mit hoztatok?")], "prompt": "Add oda mamának a virágot!", "items": ["ko", "viragcsokor", "labda"],
     "answer": "viragcsokor", "to": "mama", "then": {"cast": {"mama": {"act": "happy"}}}, "reply": [M("Jaj, de szép! Köszönöm!")]},
    rep("Ezt neked hoztuk, mama!"),
    {"t": "say", "place": "bedroom", "night": False, "props": [], "cast": [{"id": "emma", "x": 0.3}, {"id": "cica", "x": 0.62}],
     "lines": ["st12_szemet_dorzsoli", "st12_nyujtozkodik", "De Emma még ír a naplójába."]},
    trace("busz", "Mivel utaztunk ma? Írd le: busz!"),
    spell(["virag"], "És mit hoztunk mamának? Rakd ki: virág!"),
    {"t": "tap", "place": "bedroom", "night": False, "cast": [{"id": "emma", "x": 0.3}, {"id": "cica", "x": 0.62}],
     "props": [{"id": "lamp", "x": 0.86, "y": 0.42, "s": 0.2}], "lines": ["Kész a napló. Ideje aludni."], "prompt": "st_kapcsold",
     "target": "lamp", "then": {"night": True, "cast": {"emma": {"act": "sleep"}, "cica": {"act": "sleep"}}}, "reply": ["st12_jo_ejt"]},
    rep("st12_jo_ejt"),
    {"t": "reward", "lines": ["st12_kaptal_ezust_korona"]},
]},
]
