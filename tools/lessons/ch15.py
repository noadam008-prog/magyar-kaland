# Chapter 15 – "Óvodában", rewritten as connected stories (see README.md).

E = lambda t: {"k": t, "who": "emma"}
P = lambda t: {"k": t, "who": "papa"}
M = lambda t: {"k": t, "who": "mama"}
O = lambda t: {"k": t, "who": "ovono"}
KE = lambda t: {"k": t, "who": "kertesz"}
A = lambda t: {"k": t, "who": "asztalos"}
N = lambda t: {"k": t, "who": "nover"}


def rep(text, **kw):
    return {"t": "repeat", "lines": ["mondd", text], "clip": text, **kw}


def ask(q, a, **kw):
    return {"t": "ask", "lines": [q], "clip": a, **kw}


def three(a, b, c):
    return [{"id": a, "x": 1 / 6, "sz": 0.56}, {"id": b, "x": 0.5, "sz": 0.56}, {"id": c, "x": 5 / 6, "sz": 0.56}]


def four(a, b, c, d):
    return [{"id": a, "x": 0.125, "sz": 0.56}, {"id": b, "x": 0.375, "sz": 0.56}, {"id": c, "x": 0.625, "sz": 0.56}, {"id": d, "x": 0.875, "sz": 0.56}]


LESSONS = [
# 1 ------------------------------------------------------------------ Első nap az oviban
# Goal: Emma's first day at kindergarten: will she have a friend there? She packs, arrives, comforts a crying boy,
# shows him the classroom, and by lunch she has a friend.
{"id": "ch15_elso_nap", "beats": [
    {"t": "say", "place": "bedroom", "night": False, "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "sleep"}, {"id": "mama", "x": 0.72}],
     "lines": ["st15_mama_fuggony", {"k": "st15_ma_oviba", "who": "mama"}]},
    rep("Ma oviba megyek!"),
    {"t": "say", "place": "bedroom", "props": [{"id": "hatizsak", "x": 0.6, "y": 0.4, "s": 0.42}], "cast": [{"id": "emma", "x": 0.18, "sz": 0.62}, {"id": "mama", "x": 0.88}],
     "lines": [E("Mama, lesz ott barátom?"), M("Biztosan lesz!"), {"k": "st15_mit_viszel", "who": "mama"}, E("A hátizsákomat! Az iskolatáska a nővéremé.")]},
    {"t": "drag", "place": "bedroom", "props": [], "cast": [{"id": "hatizsak", "x": 0.75, "sz": 0.55}], "lines": [],
     "prompt": "st15_mi_megy_hatizsakba", "items": ["tolltarto", "labas", "kalapacs"], "answer": "tolltarto", "to": "hatizsak",
     "reply": ["st15_tolltarto_hatizsakban"]},
    ask("Mi van a hátizsákban?", "A tolltartó van benne."),
    {"t": "step", "lines": ["Várj! Írjuk rá a nevedet, hogy el ne vesszen: Emma!"], "step": {"t": "trace", "word": "emma"}},
    {"t": "step", "lines": ["Megjöttünk. Mi van kiírva az ajtóra? Rakd ki: óvoda!"], "step": {"t": "spell", "words": ["ovoda"], "n": 1}},
    {"t": "say", "place": "classroom", "props": [], "cast": [{"id": "ovono", "x": 0.3, "sz": 0.62}, {"id": "emma", "x": 0.75}],
     "lines": [{"k": "st15_szia_emma", "who": "ovono"}, O("Megmutatom a jeledet.")]},
    {"t": "say", "place": "classroom", "props": [{"id": "matrica", "x": 0.6, "y": 0.5, "s": 0.26}], "cast": [{"id": "emma", "x": 0.22, "act": "happy"}],
     "lines": ["st15_jel_matrica", "st15_kabat_fogason"]},
    ask("Mi Emma jele?", "Egy cicás matrica."),
    {"t": "say", "place": "classroom", "props": [], "cast": [{"id": "kisfiu", "x": 0.4, "sz": 0.55, "act": "sad"}, {"id": "emma", "x": 0.78}],
     "lines": ["A fogasnál áll valaki.", "st15_kisfiu_sir"]},
    {"t": "pet", "place": "classroom", "props": [], "cast": [{"id": "kisfiu", "x": 0.5, "sz": 0.6}], "lines": [],
     "prompt": "st15_vigasztald", "who": "kisfiu", "times": 3, "reply": ["st15_mar_nevet"]},
    rep("st15_mar_nevet"),
    {"t": "say", "place": "classroom", "props": [], "cast": four("tabla", "kreta", "abece", "betu"),
     "lines": [E("Gyere, nézzük meg együtt!"), "st15_a_falon", "Tábla, kréta és az ábécé. Csupa betű!"]},
    {"t": "ask", "place": "classroom", "props": [], "cast": [{"id": "ovono", "x": 0.28, "sz": 0.62}, {"id": "emma", "x": 0.72, "act": "happy"}],
     "lines": ["Az óvónő felír egy betűt a táblára.", {"k": "st15_ki_tudja", "who": "ovono"}], "clip": "Ez az A betű."},
    {"t": "say", "lines": ["st15_emma_jelentkezik", O("Ügyes vagy, Emma! Most jön az ebéd.")]},
    {"t": "say", "place": "bathroom", "props": [], "cast": [{"id": "emma", "x": 0.35}, {"id": "kisfiu", "x": 0.72, "sz": 0.55}],
     "lines": ["st15_kezet_mosunk", "A kisfiú is jön. Emmának már van barátja!"]},
    rep("Evés előtt kezet mosunk."),
    {"t": "reward", "lines": ["st15_kaptal_kituzo"]},
]},

# 2 ------------------------------------------------------------------ Mit rajzolsz? Eltört a ceruza hegye
# Goal: the nice drawings go up on the wall; Emma draws a cat, fixes the broken tip and the too-long tail,
# paints it, signs it, and it is put on the wall.
{"id": "ch15_rajz", "beats": [
    {"t": "say", "place": "classroom", "props": [], "cast": [{"id": "ovono", "x": 0.3, "sz": 0.62}, {"id": "emma", "x": 0.72, "act": "happy"}],
     "lines": [{"k": "st15_rajzolunk", "who": "ovono"}, O("A szép rajzokat kitesszük a falra."), O("Nyissátok ki a tolltartót!")]},
    rep("st15_rajzolunk"),
    {"t": "say", "place": "classroom", "props": [], "cast": four("ceruza", "szines_ceruza", "hegyezo", "radir"),
     "lines": ["Emma tolltartójában ceruza, színes ceruza, hegyező és radír van."]},
    {"t": "step", "lines": ["Hogy tudjuk, melyik Emmáé, írd rá: ceruza!"], "step": {"t": "trace", "word": "ceruza"}},
    ask("Mivel rajzolsz?", "Ceruzával rajzolok."),
    {"t": "say", "place": "classroom", "props": [{"id": "ceruza", "x": 0.6, "y": 0.55, "s": 0.28}], "cast": [{"id": "emma", "x": 0.22, "act": "sad"}],
     "lines": ["Emma cicát rajzol. Reccs!", "st15_eltort_a_hegye"]},
    {"t": "find", "place": "classroom", "props": [], "cast": three("radir", "hegyezo", "vonalzo"),
     "prompt": "st15_mivel_hegyezzuk", "answer": "hegyezo", "among": ["radir", "vonalzo"], "reply": ["st15_hegyezo_hegyez"]},
    rep("Most újra hegyes!"),
    {"t": "say", "place": "classroom", "props": [{"id": "ceruza", "x": 0.6, "y": 0.55, "s": 0.28}], "cast": [{"id": "emma", "x": 0.22, "act": "surprised"}],
     "lines": ["Emma tovább rajzol. Hoppá! Túl hosszú lett a cica farka."]},
    {"t": "find", "place": "classroom", "props": [], "cast": three("hegyezo", "toll", "radir"),
     "prompt": "st15_mivel_radirozunk", "answer": "radir", "among": ["hegyezo", "toll"], "reply": ["st15_radir_radiroz"]},
    ask("Mit radíroz ki Emma?", "A cica farkát."),
    {"t": "pet", "place": "classroom", "props": [], "cast": [{"id": "emma", "x": 0.22}, {"id": "ecset", "x": 0.65, "sz": 0.56}],
     "lines": ["A cica még fehér. Ki kell színezni!"], "prompt": "st15_most_festunk", "who": "ecset", "times": 1,
     "reply": ["Emma belemártja az ecsetet a festékbe."]},
    {"t": "ask", "place": "classroom", "props": [{"id": "ecset", "x": 0.5, "y": 0.5, "s": 0.24}],
     "cast": [{"id": "emma", "x": 0.2, "act": "happy"}, {"id": "ovono", "x": 0.8, "sz": 0.62}],
     "lines": [{"k": "st15_mit_rajzolsz", "who": "ovono"}], "clip": "Egy cicát festek."},
    {"t": "say", "lines": [{"k": "st15_cicat_festek", "who": "emma"}, O("De szép! Írjuk alá, ki ez!")]},
    {"t": "step", "lines": ["Rakd ki a kép alá: cica!"], "step": {"t": "spell", "words": ["cica"], "n": 1}},
    {"t": "say", "lines": ["Az óvónő tollal ráírja Emma nevét is.", O("Gyönyörű! Kitesszük a falra.")]},
    rep("Kitesszük a falra!"),
    {"t": "reward", "lines": ["st15_kaptal_koteny"]},
]},

# 3 ------------------------------------------------------------------ Képeslap nagymamának
# Goal: grandma sent play dough; thank her with a postcard (leaf, "köszönöm", name, stamp, postbox), then play.
{"id": "ch15_kezmuves", "beats": [
    {"t": "say", "place": "classroom", "props": [{"id": "gyurma", "x": 0.52, "y": 0.5, "s": 0.26}],
     "cast": [{"id": "emma", "x": 0.2, "act": "happy"}, {"id": "ovono", "x": 0.82, "sz": 0.62}],
     "lines": [O("Nézzétek! Emma nagymamája gyurmát küldött nekünk."), O("Köszönjük meg neki!"), {"k": "st15_kezmuves", "who": "ovono"}]},
    ask("Mit csinálunk ma?", "Képeslapot csinálunk."),
    {"t": "say", "place": "park", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "ovono", "x": 0.72, "sz": 0.62}],
     "lines": [O("Szép levelet ragasztunk rá."), {"k": "st15_leveleket_gyujtunk", "who": "ovono"}]},
    {"t": "seek", "place": "park", "cast": [], "props": [], "lines": ["st15_keresd_levelet"],
     "spots": [{"pic": "bokor", "x": 0.22, "y": 0.7, "s": 0.3, "hide": "level", "line": "st15_level_bokor"}, {"pic": "fa", "x": 0.58, "y": 0.6, "s": 0.32},
               {"pic": "ko", "x": 0.85, "y": 0.8, "s": 0.22}], "order": ["level"]},
    rep("st15_level_bokor"),
    {"t": "drag", "place": "classroom", "props": [], "cast": [{"id": "kepeslap", "x": 0.75, "sz": 0.55}], "lines": ["Itt a képeslap és a ragasztó."],
     "prompt": "st15_ragaszd_ra", "items": ["level", "szog", "fogo"], "answer": "level", "to": "kepeslap", "reply": ["st15_level_kepeslapon"]},
    {"t": "step", "lines": ["Mit írunk nagymamának? Azt, hogy: köszönöm!"], "step": {"t": "letter", "l": "ö", "word": "koszonom"}},
    rep("Köszönöm, nagymama!"),
    {"t": "step", "lines": ["Írd alá a nevedet: Emma!"], "step": {"t": "trace", "word": "emma"}},
    {"t": "find", "place": "classroom", "props": [], "cast": three("boritek", "belyeg", "matrica"),
     "lines": ["st15_elkuldjuk", "A képeslap már a borítékban van."], "prompt": "st15_mi_kell_a_boritekra", "answer": "belyeg", "among": ["boritek", "matrica"], "reply": ["st15_belyeg_ra"]},
    {"t": "drag", "place": "street", "props": [], "cast": [{"id": "postalada", "x": 0.75, "sz": 0.5}], "lines": ["Itt a postaláda."],
     "prompt": "Dobd be a borítékot a postaládába!", "items": ["labda", "boritek", "alma"], "answer": "boritek", "to": "postalada",
     "reply": ["A postás elviszi nagymamának."]},
    ask("Kinek küldjük a képeslapot?", "Nagymamának küldjük."),
    {"t": "say", "place": "classroom", "props": [{"id": "gyurma", "x": 0.6, "y": 0.55, "s": 0.28}], "cast": [{"id": "emma", "x": 0.22, "act": "happy"}],
     "lines": ["Most már játszhatunk a gyurmával!", "st15_gyurmabol_cica"]},
    ask("Mit gyúr Emma a gyurmából?", "Emma cicát gyúr."),
    rep("Gyurmából cicát gyúrok."),
    {"t": "reward", "lines": ["st15_kaptal_level_csat"]},
]},

# 4 ------------------------------------------------------------------ Torna: kell egy gól!
# Goal: there is a football match in the afternoon; Emma warms up, gets her jersey, and scores the winning goal.
{"id": "ch15_torna", "beats": [
    {"t": "say", "place": "playroom", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "dance"}, {"id": "ovono", "x": 0.72, "sz": 0.62}],
     "lines": [O("Délután focimeccs lesz. Előbb bemelegítünk!"), {"k": "st15_tornazunk", "who": "ovono"}]},
    rep("Tornázunk!"),
    {"t": "say", "place": "playroom", "props": [{"id": "rud", "x": 0.6, "y": 0.45, "s": 0.5}], "cast": [{"id": "emma", "x": 0.6, "dy": -0.25, "sz": 0.5, "act": "happy"}],
     "lines": ["st15_rudon_csimpaszkodik"]},
    ask("Mit csinál Emma a rúdon?", "Emma csimpaszkodik."),
    {"t": "pet", "place": "playroom", "props": [{"id": "dobokocka", "x": 0.75, "y": 0.6, "s": 0.26}], "cast": [{"id": "emma", "x": 0.35, "act": "happy"}],
     "lines": ["st15_dobokocka", "st15_harmat_ugrunk"], "prompt": "Érintsd meg Emmát háromszor!", "who": "emma", "times": 3,
     "reply": ["Ügyes! Emma hármat ugrott."]},
    ask("Hányat ugrott Emma?", "Emma hármat ugrott."),
    rep("st15_dobokocka"),
    {"t": "find", "place": "park", "props": [], "cast": three("mez_2", "foci", "dobokocka"),
     "lines": ["Kész a bemelegítés.", "st15_focizunk"],
     "prompt": "st15_mit_vesznek_fel", "answer": "mez_2", "among": ["foci", "dobokocka"], "reply": ["st15_mez_csapat"]},
    {"t": "step", "lines": ["Emma is kap mezt. Rakd ki rá: mez!"], "step": {"t": "spell", "words": ["mez_2"], "n": 1}},
    {"t": "step", "lines": ["Kezdődik a meccs! Írd fel a táblára: foci!"], "step": {"t": "trace", "word": "foci"}},
    {"t": "tap", "place": "park", "cast": [{"id": "emma", "x": 0.2}], "props": [{"id": "foci", "x": 0.6, "y": 0.65, "s": 0.2}],
     "lines": ["Még nincs gól. Emmához kerül a labda.", "st15_gurul_a_labda"], "prompt": "st15_rugd_meg", "target": "foci", "reply": ["st15_gol"]},
    rep("st15_gol"),
    ask("Ki rúgta a gólt?", "Emma rúgta a gólt."),
    {"t": "say", "place": "park", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "ovono", "x": 0.72, "sz": 0.62}],
     "lines": [O("Nyert a csapatunk! Szép volt, Emma!")]},
    rep("A mi csapatunk nyert!"),
    {"t": "reward", "lines": ["st15_kaptal_fejpant"]},
]},

# 5 ------------------------------------------------------------------ Az ovikertben: tele a kert levéllel
# Goal: Emma wants to play in the sandbox, but the wind filled it with leaves and the spade is gone; she helps the
# gardener clear the leaves, finds the spade with his telescope, labels the tools and builds her sandcastle.
{"id": "ch15_kert", "beats": [
    {"t": "say", "place": "park", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "cica", "x": 0.72}],
     "lines": ["st15_kimegyunk", E("Homokozni szeretnék!")]},
    {"t": "say", "place": "garden", "props": [], "cast": [{"id": "kertesz", "x": 0.3, "sz": 0.62}, {"id": "emma", "x": 0.75}],
     "lines": ["Jaj! A szél telefújta a kertet levelekkel.", "A homokozó is tele van levéllel.", "A kertész bácsi egyedül van."]},
    {"t": "ask", "lines": [{"k": "st15_kertesz_bacsi", "who": "kertesz"}], "clip": "Igen, segítek!"},
    {"t": "say", "place": "garden", "props": [], "cast": three("aso", "gereblye", "metszoollo"),
     "lines": ["A bácsi kinyitja a szerszámos ládát.", "Van benne ásó, gereblye és metszőolló. De hol a lapát?"]},
    {"t": "find", "place": "garden", "props": [], "cast": three("gereblye", "aso", "metszoollo"),
     "prompt": "st15_mivel_gyujtjuk_levelet", "answer": "gereblye", "among": ["aso", "metszoollo"], "reply": ["st15_gereblye_level"]},
    rep("A gereblyével szedjük össze."),
    {"t": "home", "place": "garden", "cast": [{"id": "emma", "x": 0.86, "sz": 0.62}], "props": [{"id": "kosar", "x": 0.45, "y": 0.6, "s": 0.34}],
     "lines": ["Kész a kupac. Tedd a kosárba, amit a szél lefújt!"], "items": ["makk", "toboz", "falevel"], "ask": True, "target": "kosar"},
    ask("Mi van a kosárban?", "Falevél, makk és toboz."),
    {"t": "say", "place": "garden", "props": [], "cast": [{"id": "kertesz", "x": 0.3, "sz": 0.62}, {"id": "emma", "x": 0.75, "act": "sad"}],
     "lines": [KE("Köszönöm, Emma! Tiszta a kert."), E("De lapát nélkül nem tudok homokozni!")]},
    {"t": "pet", "place": "garden", "props": [], "cast": [{"id": "kertesz", "x": 0.2, "sz": 0.62}, {"id": "tavcso", "x": 0.6, "sz": 0.56}],
     "lines": [KE("Keressük meg! Itt a távcsövem.")], "prompt": "st15_tavcsovel", "who": "tavcso", "times": 1,
     "reply": ["Emma belenéz a távcsőbe."]},
    {"t": "say", "place": "garden", "props": [], "cast": [{"id": "madar", "x": 0.6, "dy": -0.3, "sz": 0.4}, {"id": "emma", "x": 0.22, "act": "happy"}],
     "lines": ["st15_madar_a_fan"]},
    rep("st15_madar_a_fan"),
    {"t": "say", "place": "garden", "props": [{"id": "lapat", "x": 0.6, "y": 0.6, "s": 0.26}], "cast": [{"id": "emma", "x": 0.25, "act": "happy"}],
     "lines": ["A madár lenéz. A fa alatt ott a lapát!"]},
    ask("Hol van a lapát?", "A lapát a fa alatt van."),
    {"t": "say", "place": "garden", "props": [], "cast": [{"id": "kertesz", "x": 0.3, "sz": 0.62}, {"id": "emma", "x": 0.75, "act": "happy"}],
     "lines": [KE("Jelöljük meg a szerszámokat, hogy mindig meglegyenek!")]},
    {"t": "step", "lines": ["Erre írd rá: ásó!"], "step": {"t": "trace", "word": "aso"}},
    {"t": "step", "lines": ["Erre pedig rakd ki: lapát!"], "step": {"t": "spell", "words": ["lapat"], "n": 1}},
    {"t": "say", "place": "garden", "props": [{"id": "funyirogep", "x": 0.6, "y": 0.6, "s": 0.34}], "cast": [{"id": "kertesz", "x": 0.25, "sz": 0.62}],
     "lines": [KE("Most már lenyírhatom a füvet."), "st15_funyiro_zug"]},
    {"t": "say", "place": "beach", "props": [{"id": "lapat", "x": 0.6, "y": 0.6, "s": 0.26}], "cast": [{"id": "emma", "x": 0.25, "act": "happy"}],
     "lines": ["A lapátot Emma kölcsönkapja.", "A homokozó is tiszta már.", "st15_homokozunk"]},
    rep("Emma homokvárat épít."),
    {"t": "reward", "lines": ["st15_kaptal_kesztyu"]},
]},

# 6 ------------------------------------------------------------------ Barkácssarok: lötyög a szék
# Goal: Emma's chair wobbles; with the caretaker she hammers in a nail and tightens a screw until she can sit on it.
{"id": "ch15_barkacs", "beats": [
    {"t": "say", "place": "classroom", "props": [{"id": "szek", "x": 0.6, "y": 0.6, "s": 0.3}], "cast": [{"id": "emma", "x": 0.22, "act": "sad"}],
     "lines": ["Emma le akar ülni.", "st15_szek_lotyog"]},
    rep("st15_szek_lotyog"),
    {"t": "say", "place": "classroom", "props": [], "cast": [{"id": "asztalos", "x": 0.3, "sz": 0.62}, {"id": "emma", "x": 0.75, "act": "happy"}],
     "lines": [{"k": "st15_gondnok_bacsi", "who": "asztalos"}]},
    {"t": "say", "place": "classroom", "props": [], "cast": four("kalapacs", "szog", "csavar", "csavarhuzo"),
     "lines": ["A bácsi táskájában kalapács, szög, csavar és csavarhúzó van."]},
    {"t": "step", "lines": ["Kell egy szög. Melyik dobozban van? Rakd ki: szög!"], "step": {"t": "spell", "words": ["szog"], "n": 1}},
    {"t": "find", "place": "classroom", "props": [], "cast": three("csavarhuzo", "kalapacs", "fogo"),
     "prompt": "st15_mivel_verjuk_szoget", "answer": "kalapacs", "among": ["csavarhuzo", "fogo"], "reply": ["st15_kalapacs_szog"]},
    ask("Mivel ütjük be a szöget?", "A kalapáccsal ütjük be."),
    {"t": "pet", "place": "classroom", "props": [], "cast": [{"id": "szog", "x": 0.5, "sz": 0.6}], "lines": ["A bácsi tartja a széket."],
     "prompt": "Üss a szögre háromszor! Érintsd meg!", "who": "szog", "times": 3, "reply": ["Kopp, kopp, kopp! Bent van a szög."]},
    rep("Kopp, kopp, kopp!"),
    {"t": "say", "place": "classroom", "props": [{"id": "szek", "x": 0.6, "y": 0.6, "s": 0.3}], "cast": [{"id": "emma", "x": 0.22, "act": "sad"}],
     "lines": ["A szék még mindig lötyög. Kilazult egy csavar is!"]},
    {"t": "find", "place": "classroom", "props": [], "cast": three("furesz", "csavarhuzo", "kalapacs"),
     "prompt": "st15_mivel_csavarunk", "answer": "csavarhuzo", "among": ["furesz", "kalapacs"], "reply": ["st15_csavarhuzo"]},
    rep("st15_csavarhuzo"),
    {"t": "say", "place": "classroom", "props": [], "cast": three("fogo", "furesz", "furogep"),
     "lines": ["Kész! A bácsi elpakol, Emma segíteni akar.", "A fogóért, a fűrészért és a fúrógépért nyúl.", "st15_veszelyes"]},
    ask("Ki foghatja meg a fűrészt?", "Csak a felnőttek."),
    {"t": "say", "place": "classroom", "props": [{"id": "szek", "x": 0.6, "y": 0.6, "s": 0.3}], "cast": [{"id": "emma", "x": 0.22, "act": "happy"}],
     "lines": ["Emma inkább kipróbálja a széket.", "st15_szek_jo"]},
    ask("Lötyög még a szék?", "Már nem lötyög."),
    {"t": "step", "lines": ["Ez most a legjobb szék. Most írd le: szék!"], "step": {"t": "trace", "word": "szek"}},
    rep("Köszönöm, bácsi!"),
    {"t": "reward", "lines": ["st15_kaptal_sisak"]},
]},

# 7 ------------------------------------------------------------------ Délután: Emma is tanulni akar
# Goal: Emma wants to read and write like her big sister: she dreams it at nap time, hurries home to her,
# learns with her, writes her name, and at bedtime shows papa what she can do.
{"id": "ch15_delutan", "beats": [
    {"t": "say", "place": "bedroom", "night": False, "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "sleep"}, {"id": "kislany", "x": 0.72, "sz": 0.55, "act": "sleep"}],
     "lines": ["st15_csendes_piheno", "st15_alszik_almodik", "Azt álmodja, hogy már tud írni és olvasni.", "Éppen úgy, mint a nővére."]},
    {"t": "say", "place": "classroom", "props": [], "cast": [{"id": "ovono", "x": 0.3, "sz": 0.62}, {"id": "emma", "x": 0.75, "act": "sad"}],
     "lines": ["st15_ovono_porszivoz", "Zúg a porszívó. Emma felébred.", E("Jaj! Álmomban tudtam olvasni.")]},
    ask(O("Mit szeretnél, Emma?"), "Olvasni szeretnék."),
    {"t": "say", "lines": [O("A nővéred már iskolás. Kérd meg, tanítson!")]},
    {"t": "say", "place": "gate", "props": [], "cast": [{"id": "mama", "x": 0.3}, {"id": "emma", "x": 0.72, "act": "happy"}],
     "lines": [{"k": "st15_mama_jon", "who": "mama"}, "st15_felveszi_kabatot", E("Siessünk, mama! A nővéremmel akarok tanulni.")]},
    rep("Megyünk haza!"),
    {"t": "say", "place": "desk", "props": [], "cast": [{"id": "nover", "x": 0.3, "sz": 0.6}, {"id": "emma", "x": 0.75}], "lines": ["st15_nover_tanul"]},
    {"t": "say", "place": "desk", "props": [], "cast": three("tankonyv", "fuzet", "toll"),
     "lines": ["Az asztalán tankönyv, füzet és toll van.", "st15_nover_ir_szamol"]},
    rep("st15_nover_ir_szamol"),
    {"t": "say", "place": "desk", "props": [], "cast": [{"id": "nover", "x": 0.3, "sz": 0.6}, {"id": "emma", "x": 0.75, "act": "sad"}],
     "lines": [E("Én is tanulni akarok!"), N("Jó! Gyere, olvassunk együtt!")]},
    {"t": "step", "lines": ["Olvasd el a szavakat a nővérrel!"], "step": {"t": "read", "words": ["ovoda", "ceruza", "foci"], "n": 3}},
    {"t": "say", "place": "desk", "props": [{"id": "fuzet", "x": 0.6, "y": 0.55, "s": 0.28}], "cast": [{"id": "emma", "x": 0.22, "act": "happy"}],
     "lines": ["A nővér ad egy füzetet.", "st15_emma_is_ir"]},
    {"t": "step", "lines": ["Írd a füzetbe a nevedet: Emma!"], "step": {"t": "trace", "word": "emma"}},
    ask("Mit ír Emma a füzetbe?", "Emma a nevét írja."),
    {"t": "say", "place": "bedroom", "night": True, "props": [{"id": "mesekonyv", "x": 0.6, "y": 0.55, "s": 0.26}],
     "cast": [{"id": "emma", "x": 0.25, "act": "happy"}, {"id": "papa", "x": 0.85, "sz": 0.8}],
     "lines": ["st15_papa_mesel", E("Papa, ma leírtam a nevemet!"), P("Mit olvassunk ma este?")]},
    {"t": "step", "lines": ["Emma megmutatja, mit kér. Rakd ki: könyv!"], "step": {"t": "spell", "words": ["konyv"], "n": 1}},
    ask("Ki olvas mesét?", "Papa olvas mesét."),
    {"t": "say", "place": "bedroom", "night": True, "props": [], "cast": [{"id": "emma", "x": 0.25, "act": "sleep"}, {"id": "papa", "x": 0.85, "sz": 0.8}],
     "lines": ["Vége a mesének. Emma elalszik.", "st15_ajtot_bezar", {"k": "st15_jo_ejt", "who": "papa"}]},
    rep("Jó éjszakát, papa!"),
    {"t": "reward", "night": False, "lines": ["st15_kaptal_haloing"]},
]},
]
