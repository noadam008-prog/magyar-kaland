# Chapter 16 – "Utazás Tokióba", rewritten as connected stories (see README.md and ch1.py).
#
# No new letters in this chapter: the writing steps are whole words she writes without help
# (a name tag, a sign, a ticket, a postcard).

E = lambda t: {"k": t, "who": "emma"}
P = lambda t: {"k": t, "who": "papa"}
M = lambda t: {"k": t, "who": "mama"}
C = lambda t: {"k": t, "who": "cica"}
B = lambda t: {"k": t, "who": "baratno"}


def rep(text, **kw):
    return {"t": "repeat", "lines": ["mondd", text], "clip": text, **kw}


def ask(q, a, **kw):
    return {"t": "ask", "lines": [q], "clip": a, **kw}


def pics(*ids):
    """Picture cards side by side, as the original lessons lay them out."""
    n = len(ids)
    return [{"id": i, "x": (2 * k + 1) / (2 * n), "sz": 0.56} for k, i in enumerate(ids)]


def find(place, ids, prompt, answer, reply, lines=None):
    b = {"t": "find", "place": place, "props": [], "cast": pics(*ids), "prompt": prompt, "answer": answer,
         "among": [i for i in ids if i != answer], "reply": reply}
    if lines:
        b["lines"] = lines
    return b


def trace(word, *lines):
    return {"t": "step", "lines": list(lines), "step": {"t": "trace", "word": word}}


def spell(words, *lines):
    words = [words] if isinstance(words, str) else words
    return {"t": "step", "lines": list(lines), "step": {"t": "spell", "words": words, "n": len(words)}}


LESSONS = [
# 1 ------------------------------------------------------------------ Autóval a repülőtérre
{"id": "ch16_auto", "beats": [
    {"t": "say", "place": "gate", "props": [{"id": "japan", "x": 0.6, "y": 0.45, "s": 0.3}],
     "cast": [{"id": "emma", "x": 0.22, "act": "happy"}, {"id": "papa", "x": 0.85, "sz": 0.8}], "lines": [P("st16_japanba")]},
    ask("Hova megyünk?", "Tokióba megyünk."),
    {"t": "drag", "place": "bedroom", "props": [], "cast": [{"id": "borond", "x": 0.75, "sz": 0.5}], "lines": ["st16_pakolunk"],
     "prompt": "st16_mi_megy_borondbe", "items": ["pizsama", "traktor", "szan"], "answer": "pizsama", "to": "borond",
     "reply": ["st16_pizsama_borondben"]},
    rep("st16_pizsama_borondben"),
    trace("emma", "Kié ez a bőrönd? Tegyünk rá névtáblát!", "Írd rá: Emma!"),
    {"t": "meet", "place": "gate", "props": [], "cast": pics("auto", "kerek", "gumi", "fenyszoro"),
     "lines": ["st16_az_autonk", "Előbb megnézzük az autót. Mi ez?"], "prompt": "st_erintsd_meg", "who": ["auto", "kerek", "gumi", "fenyszoro"]},
    ask("Mivel megyünk a repülőtérre?", "Autóval megyünk."),
    {"t": "tap", "place": "gate", "cast": [{"id": "emma", "x": 0.25}, {"id": "papa", "x": 0.88, "sz": 0.8}],
     "props": [{"id": "biztonsagi_ov", "x": 0.6, "y": 0.5, "s": 0.3}], "lines": [P("st16_mi_az_elso")],
     "prompt": "st16_csatold_be", "target": "biztonsagi_ov", "reply": ["st16_kattan", P("st16_mindig_bekotjuk")]},
    rep("st16_kattan"),
    {"t": "meet", "place": "street", "props": [], "cast": pics("teherauto", "furgon", "lakokocsi", "taxi"),
     "lines": [P("st16_papa_vezet_radio"), "st16_az_uton"], "prompt": "st_erintsd_meg", "who": ["teherauto", "furgon", "lakokocsi", "taxi"]},
    {"t": "say", "place": "street", "props": [{"id": "mentoauto", "x": 0.6, "y": 0.6, "s": 0.4}],
     "cast": [{"id": "emma", "x": 0.2, "act": "surprised"}, {"id": "papa", "x": 0.9, "sz": 0.8}],
     "lines": ["st16_mento_jon", P("st16_felre_allunk")]},
    find("street", ["mentoauto", "rendorauto", "tuzoltoauto"], "q_rendorauto", "rendorauto", ["st16_rendorauto_vigyaz"],
         lines=["Elment a mentő. De ki jön még mögötte?"]),
    {"t": "say", "place": "mountain", "props": [{"id": "alagut", "x": 0.5, "y": 0.55, "s": 0.5}], "cast": [],
     "lines": ["Szabad az út, megyünk tovább.", "st16_alagut", "st16_fenyszoro_vilagit"]},
    rep("st16_fenyszoro_vilagit"),
    spell("auto", "Kint vagyunk az alagútból. Ott a parkoló!", "Mi van a táblára írva? Rakd ki: autó!"),
    {"t": "say", "place": "airport", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "papa", "x": 0.72}],
     "lines": ["st16_repuloteren", P("Időben ideértünk!")]},
    ask("Hova érkeztünk meg?", "A repülőtérre."),
    {"t": "reward", "lines": ["st16_kaptal_borond"]},
]},

# 2 ------------------------------------------------------------------ A repülőtéren
{"id": "ch16_repulo", "beats": [
    {"t": "say", "place": "airport", "props": [],
     "cast": [{"id": "emma", "x": 0.25, "act": "happy"}, {"id": "mama", "x": 0.6}, {"id": "cica", "x": 0.88, "sz": 0.6}],
     "lines": ["st16_repuloteren", M("st16_hol_a_jegy")]},
    rep("st16_repuloteren"),
    {"t": "say", "cast": [{"id": "emma", "x": 0.3, "act": "sad"}, {"id": "mama", "x": 0.7}],
     "lines": [M("Feladjuk a bőröndöt. De hol van a cica?")]},
    {"t": "seek", "place": "airport", "cast": [], "props": [], "lines": ["A cica elbújt a bőröndök között. Keresd meg!"],
     "spots": [{"e": "🧳", "x": 0.2, "y": 0.7, "s": 0.28}, {"e": "🧳", "x": 0.5, "y": 0.74, "s": 0.26, "hide": "cica"},
               {"e": "🧳", "x": 0.8, "y": 0.7, "s": 0.28, "hide": "maci"}], "order": ["cica"], "say": {"cica": "st_miau"}},
    ask("Hol volt a cica?", "A bőrönd mögött."),
    trace("cica", M("Írjunk névtáblát a cicának, hogy el ne vesszen!"), "Írd rá: cica!"),
    find("airport", ["lift", "mozgolepcso", "borond"], "st16_melyik_lepcso_mozog", "mozgolepcso", ["st16_lepcso_megy"],
         lines=["st16_felmegyunk"]),
    ask("Mivel megyünk fel?", "Mozgólépcsővel megyünk."),
    {"t": "meet", "place": "airport", "props": [], "cast": pics("repulo", "helikopter", "leghajo"),
     "lines": ["Fent nagy ablak van.", "st16_mi_repul"], "prompt": "st_erintsd_meg", "who": ["repulo", "helikopter", "leghajo"]},
    find("airport", ["helikopter", "leghajo", "repulo"], "st16_mivel_repulunk", "repulo", ["st16_mi_repulunk"]),
    ask("Mivel utazunk?", "Repülővel utazunk."),
    spell("repulo", "A kapunál nagy tábla van. Ott kell beszállni!", "Mi van ráírva? Rakd ki: repülő!"),
    {"t": "say", "place": "airport", "props": [{"id": "repulo", "x": 0.55, "y": 0.4, "s": 0.5}],
     "cast": [{"id": "emma", "x": 0.18, "sz": 0.62, "act": "happy"}, {"id": "cica", "x": 0.86, "sz": 0.45, "act": "happy"}],
     "lines": [M("Beszállás! Ülj az ablakhoz, Emma!"), C("Miau! Én is repülök!")]},
    rep("Én is repülök!"),
    {"t": "say", "cast": [], "lines": ["st16_felszallunk", "st16_felhok_felett"]},
    rep("st16_felhok_felett"),
    {"t": "reward", "lines": ["st16_kaptal_pilota"]},
]},

# 3 ------------------------------------------------------------------ Tokióban
{"id": "ch16_tokio", "beats": [
    {"t": "say", "place": "tokyo", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "baratno", "x": 0.72, "sz": 0.55}],
     "lines": ["st16_mama_telefonal", "st16_megerkeztunk", B("st16_konnichiwa")]},
    ask(B("Hogy hívnak?"), "Emma vagyok."),
    {"t": "say", "props": [{"id": "felhokarcolo", "x": 0.55, "y": 0.42, "s": 0.6}],
     "cast": [{"id": "emma", "x": 0.15, "act": "surprised"}, {"id": "baratno", "x": 0.9, "sz": 0.5}],
     "lines": [B("Megmutatom a várost! Nézd, milyen magas ház!"), "st16_felhokarcolo"]},
    rep("st16_felhokarcolo"),
    {"t": "say", "lines": ["st16_liftel_fel", "st16_fentrol"]},
    ask("Milyen a felhőkarcoló?", "Nagyon magas."),
    {"t": "meet", "place": "tokyo", "props": [], "cast": pics("metro", "villamos", "trolibusz", "busz"),
     "lines": ["Fentről látjuk az utcát.", "st16_varosi_jarmuvek"], "prompt": "st_erintsd_meg", "who": ["metro", "villamos", "trolibusz", "busz"]},
    {"t": "say", "place": "tokyo", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "baratno", "x": 0.72, "sz": 0.55}],
     "lines": [B("Játsszunk! Mi jármű, és mi állat?")]},
    {"t": "sort", "bins": [{"world": "jarmu", "icon": "auto", "items": ["villamos", "busz", "bicikli"]},
                           {"world": "tanya", "icon": "tehen", "items": ["malac", "nyul", "csibe"]}]},
    find("tokyo", ["villamos", "metro", "busz"], "st16_mi_megy_fold_alatt", "metro", ["st16_metro_fold_alatt"],
         lines=["Ügyes! Most menjünk tovább. De mivel?"]),
    rep("st16_metro_fold_alatt"),
    spell("metro", B("Keressük meg a lejáratot! Ott a tábla."), "Mi van ráírva? Rakd ki: metró!"),
    {"t": "say", "place": "tokyo", "props": [{"id": "motor", "x": 0.6, "y": 0.6, "s": 0.34}], "cast": [{"id": "emma", "x": 0.2}],
     "lines": ["Feljövünk a metróból. Itt bicikli, roller és robogó megy.", "st16_kerekek", "st16_motorozik"]},
    rep("st16_motorozik"),
    {"t": "say", "place": "tokyo", "props": [{"id": "fulke", "x": 0.6, "y": 0.55, "s": 0.4}],
     "cast": [{"id": "emma", "x": 0.2, "act": "happy"}, {"id": "baratno", "x": 0.4, "sz": 0.5}], "lines": ["st16_fenykep_fulke"]},
    trace("japan", "A képet elküldjük nagymamának.", "Írd rá, hol készült: Japán!"),
    ask("Hol készült a kép?", "Tokióban."),
    {"t": "reward", "lines": ["st16_kaptal_kimono"]},
]},

# 4 ------------------------------------------------------------------ Szuper gyorsvonat
{"id": "ch16_vonat", "beats": [
    {"t": "say", "place": "station", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "papa", "x": 0.72}],
     "lines": [P("st16_vonattal"), "st16_szuper_gyors"]},
    rep("st16_szuper_gyors"),
    trace("jegy", P("Előbb jegyet veszünk a gépnél."), "Írd be a gépbe: jegy!"),
    {"t": "meet", "place": "station", "props": [], "cast": pics("mozdony", "kocsi", "etkezokocsi"),
     "lines": ["Megvan a jegy! Már bent áll a vonat.", "st16_a_vonat_reszei"], "prompt": "st_erintsd_meg", "who": ["mozdony", "kocsi", "etkezokocsi"]},
    find("station", ["kocsi", "mozdony", "etkezokocsi"], "st16_mi_huzza", "mozdony", ["st16_mozdony_huz"]),
    {"t": "say", "place": "station", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "papa", "x": 0.72}],
     "lines": [P("Felszállunk! Indul a vonat.")]},
    ask(P("Éhes vagy, Emma?"), "Igen, éhes vagyok."),
    find("station", ["mozdony", "etkezokocsi", "kocsi"], "st16_hol_eszunk", "etkezokocsi", ["st16_etkezokocsiban"]),
    {"t": "count", "place": "station", "props": [], "cast": [{"id": "emma", "x": 0.75}],
     "lines": ["Az étkezőkocsiban vagyunk.", E("Két kekszet kérek!")], "prompt": "st_tedd_tanyerra", "item": "keksz", "to": "emma", "n": 2,
     "then": {"cast": {"emma": {"act": "eat"}}}, "reply": [E("Köszönöm! Finom.")]},
    ask("Hány kekszet eszik Emma?", "Két kekszet."),
    {"t": "say", "place": "station", "props": [{"id": "tehervonat", "x": 0.5, "y": 0.6, "s": 0.6}], "cast": [],
     "lines": ["Kinézünk az ablakon. Mi megy ott?", "st16_tehervonat"]},
    rep("Ez egy tehervonat."),
    {"t": "say", "place": "mountain", "props": [{"id": "vonat", "x": 0.5, "y": 0.6, "s": 0.5}], "cast": [],
     "lines": ["A mi vonatunk nem lassú!", "st16_gyors_vonat_suhan"]},
    rep("Suhan a vonat!"),
    spell("vonat", "Jön a kalauz. Emma rajzol neki egy vonatot.", "Írd a kép alá: vonat!"),
    ask("Mi húzza a vonatot?", "st16_mozdony_huz"),
    {"t": "say", "place": "station", "props": [], "cast": [{"id": "tavolsagi_busz", "x": 0.5, "sz": 0.56}],
     "lines": ["Megérkeztünk! Az állomás előtt egy busz vár.", "st16_tavolsagi_busz"]},
    {"t": "reward", "lines": ["st16_kaptal_kalauz"]},
]},

# 5 ------------------------------------------------------------------ Hajóval a szigetre
{"id": "ch16_vizen", "beats": [
    {"t": "say", "place": "beach", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "mama", "x": 0.72}],
     "lines": [M("st16_szigetre")]},
    ask("Hova megyünk?", "Egy szigetre megyünk."),
    find("beach", ["kabat", "mentomelleny", "melleny"], "Mit veszünk fel a vízen?", "mentomelleny", [M("st16_mentomelleny")],
         lines=[M("Előbb fel kell venni valamit!")]),
    rep("Mentőmellényt veszünk fel."),
    {"t": "meet", "place": "beach", "props": [], "cast": pics("komp", "hajo", "oceanjaro"),
     "lines": ["A kikötőben vagyunk.", "st16_nagy_hajok"], "prompt": "st_erintsd_meg", "who": ["komp", "hajo", "oceanjaro"]},
    trace("komp", "Melyikre szálljunk fel? A jegyünkön ez áll: komp.", "Írd le te is: komp!"),
    find("beach", ["motorcsonak", "komp", "halaszbarka"], "Melyik a komp?", "komp", ["Ez a komp. Felszállunk!"]),
    find("beach", ["motorcsonak", "vitorlashajo", "halaszbarka"], "st16_mit_visz_a_szel", "vitorlashajo", ["st16_szel_viszi"],
         lines=["Indul a komp! Körülöttünk kis hajók úsznak.", "st16_kisebb_hajok"]),
    rep("A vitorláshajót viszi a szél."),
    {"t": "say", "place": "underwater", "props": [], "cast": [{"id": "delfin", "x": 0.5, "sz": 0.6, "act": "happy"}],
     "lines": ["st16_delfin_uszik"]},
    {"t": "pet", "place": "underwater", "props": [], "cast": [{"id": "delfin", "x": 0.5, "sz": 0.6}],
     "lines": ["A delfin odaúszik hozzánk."], "prompt": "Simogasd meg a delfint!", "who": "delfin", "times": 3,
     "reply": ["A delfin örül. Ugrik egy nagyot!"]},
    ask("Ki úszik a hajó mellett?", "Egy delfin."),
    {"t": "say", "place": "beach", "props": [{"id": "horgony", "x": 0.6, "y": 0.6, "s": 0.3}], "cast": [{"id": "emma", "x": 0.22}],
     "lines": ["Ott a sziget!", "st16_horgony"]},
    {"t": "say", "place": "beach", "props": [], "cast": pics("evezos_csonak", "evezo", "kenu"),
     "lines": ["Csónakkal megyünk ki a partra.", "st16_evezunk"]},
    rep("Egy, kettő, egy, kettő!"),
    {"t": "tap", "place": "beach", "cast": [{"id": "papa", "x": 0.25}], "props": [{"id": "labda", "x": 0.62, "y": 0.45, "s": 0.18}],
     "lines": ["Kint vagyunk a parton. Labdázunk!", "st16_papa_dobja"], "prompt": "st16_kapd_el", "target": "labda", "reply": ["st16_elkaptad"]},
    rep("st16_papa_dobja"),
    spell("hajo", "Emma a homokba rajzol egy hajót.", "Írd alá: hajó!"),
    ask("Mit rajzolt Emma a homokba?", "Egy hajót."),
    {"t": "reward", "lines": ["st16_kaptal_melleny"]},
]},

# 6 ------------------------------------------------------------------ Hegyen, völgyön
{"id": "ch16_hegyek", "beats": [
    {"t": "say", "place": "snow", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "papa", "x": 0.72}],
     "lines": ["st16_hegyekben", "st16_hoban"]},
    ask("Mi van fent a hegyen?", "Fent hó van."),
    {"t": "say", "props": [{"id": "sifelvono", "x": 0.6, "y": 0.4, "s": 0.42}],
     "cast": [{"id": "emma", "x": 0.18, "sz": 0.62, "act": "happy"}, {"id": "papa", "x": 0.9, "sz": 0.7}],
     "lines": [P("Sífelvonóval megyünk fel.")]},
    rep("Sífelvonóval megyünk fel."),
    {"t": "say", "cast": [{"id": "emma", "x": 0.18, "sz": 0.62, "act": "sad"}, {"id": "papa", "x": 0.9, "sz": 0.7}],
     "lines": [P("Lefényképezem a sífelvonót!"), "Jaj! A kép leesett, és szétesett.", P("Semmi baj. Rakjuk össze!")]},
    {"t": "puzzle", "pic": "pz_ch16_hegyek", "name": "sifelvono"},
    trace("ho", "Kész a kép! Elküldjük nagymamának.", "Írd rá, mi van a hegyen: hó!"),
    find("snow", ["szan", "sifelvono", "kenu"], "st16_mivel_csuszunk_le", "szan", ["st16_szannal_le"],
         lines=["Most le kell jutni a hegyről."]),
    ask("Mivel csúszunk le?", "Szánkóval csúszunk le."),
    {"t": "say", "place": "farm", "props": [], "cast": [{"id": "emma", "x": 0.3}], "lines": ["st16_lent_a_volgyben"]},
    find("farm", ["traktor", "lovaskocsi", "versenyauto"], "st16_mit_huz_a_lo", "lovaskocsi", ["st16_lo_huzza"], lines=["st16_falun"]),
    rep("st16_lo_huzza"),
    spell("lo", "Felülünk a lovaskocsira. A ló nyakában névtábla lóg.", "Mi van ráírva? Rakd ki: ló!"),
    {"t": "say", "place": "park", "props": [{"id": "versenyauto", "x": 0.6, "y": 0.62, "s": 0.34}],
     "cast": [{"id": "emma", "x": 0.2, "act": "surprised"}], "lines": ["A lovaskocsi lassan megy. De mi jön ott?", "st16_versenyauto"]},
    ask("Melyik a gyorsabb?", "A versenyautó gyorsabb."),
    {"t": "say", "place": "mountain", "props": [{"id": "leghajo", "x": 0.55, "y": 0.35, "s": 0.45}],
     "cast": [{"id": "emma", "x": 0.2, "act": "happy"}], "lines": ["Emma felnéz az égre.", "st16_leghajo"]},
    rep("Az égen egy léghajó repül."),
    {"t": "reward", "lines": ["st16_kaptal_sakura"]},
]},

# 7 ------------------------------------------------------------------ Mivel utazunk?
{"id": "ch16_mivel", "beats": [
    {"t": "say", "place": "airport", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "cica", "x": 0.7}],
     "lines": ["st16_hazarepulunk", "Emma képeslapot ír nagymamának az utazásról."]},
    rep("Hazarepülünk!"),
    trace("japan", "Honnan jön a képeslap?", "Írd rá: Japán!"),
    find("airport", ["repulo", "hajo", "vonat"], "st16_mivel_mentunk_japanba", "repulo", ["st16_repulovel"],
         lines=[C("Mit írunk még rá?"), "st16_emlekszel"]),
    ask("Mivel mentünk Japánba?", "Repülővel mentünk."),
    find("tokyo", ["villamos", "metro", "taxi"], "st16_mivel_mentunk_fold_alatt", "metro", ["st16_metroval"]),
    rep("Metróval mentünk a föld alatt."),
    find("beach", ["komp", "kenu", "roller"], "st16_mivel_mentunk_szigetre", "komp", ["st16_komppal"]),
    ask("Mivel mentünk a szigetre?", "Komppal mentünk."),
    spell(["vonat", "hajo", "auto"], "Emma mindent ráír a képeslapra.", "Rakd ki a szavakat!"),
    {"t": "step", "lines": [C("Miau! Olvasd fel nekem, Emma!")], "step": {"t": "read", "words": ["vonat", "hajo", "auto"], "n": 3}},
    find("gate", ["kormany", "biztonsagi_ov", "kerek"], "st16_mit_csatolunk_be", "biztonsagi_ov", ["st16_kattan"],
         lines=["Leszállt a repülő. Autóval megyünk haza."]),
    {"t": "say", "place": "bedroom", "night": True, "props": [],
     "cast": [{"id": "emma", "x": 0.3, "act": "sleep"}, {"id": "cica", "x": 0.72, "act": "sleep"}], "lines": ["st16_itthon"]},
    rep("Itthon vagyunk."),
    {"t": "say", "place": "space", "night": True, "props": [{"id": "urhajo", "x": 0.5, "y": 0.45, "s": 0.45}], "cast": [],
     "lines": ["Emma álmodik.", "st16_unnepeljuk"]},
    ask("Mivel repül Emma álmában?", "Űrhajóval repül."),
    {"t": "reward", "lines": ["st16_kaptal_urhajos"]},
]},
]
