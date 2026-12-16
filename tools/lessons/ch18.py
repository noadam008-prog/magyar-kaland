# Chapter 18 – "Évszakok és ünnepek", rewritten as connected stories (see README.md and ch1.py).
# New letter: Ű (fű), taught in the first lesson and used again in fű and tűz.

E = lambda t: {"k": t, "who": "emma"}
P = lambda t: {"k": t, "who": "papa"}
M = lambda t: {"k": t, "who": "mama"}
C = lambda t: {"k": t, "who": "cica"}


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
# 1 ------------------------------------------------------------------ Tavaszi eső
{"id": "ch18_tavasz", "beats": [
    # Goal: Emma's seed will not grow – it needs rain, then sun; then the whole garden wakes up.
    {"t": "say", "place": "bedroom", "props": [{"id": "naptar", "x": 0.6, "y": 0.5, "s": 0.3}], "cast": [{"id": "emma", "x": 0.22, "act": "happy"}],
     "lines": ["st18_naptar", "st18_tavasz_jon"]},
    ask("Milyen évszak van?", "Tavasz van."),
    {"t": "say", "place": "garden", "props": [{"id": "noveny", "e": "🌱", "x": 0.6, "y": 0.66, "s": 0.12}],
     "cast": [{"id": "emma", "x": 0.2, "act": "sad"}, {"id": "cica", "x": 0.88, "sz": 0.6}],
     "lines": ["Emma magot ültetett a kertben. De nem nő!", C("Miau! A magnak eső kell.")]},
    {"t": "say", "place": "garden", "props": [{"id": "esik_az_eso", "x": 0.5, "y": 0.48, "s": 0.5}], "cast": [],
     "lines": ["Nézd, jön egy felhő!", "w_esik_az_eso"]},
    ask("Milyen az idő?", "w_esik_az_eso"),
    {"t": "say", "place": "garden", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "cica", "x": 0.75, "sz": 0.6}],
     "lines": ["st18_esernyo", "st18_pocsolyaba_ugrunk"]},
    rep("Csobb! Beleugrunk a pocsolyába!"),
    {"t": "say", "place": "garden", "props": [{"id": "sut_a_nap", "x": 0.5, "y": 0.48, "s": 0.5}], "cast": [],
     "lines": ["Elállt az eső.", "w_sut_a_nap", "st18_kisutott"]},
    {"t": "grow", "place": "garden", "cast": [{"id": "emma", "x": 0.2}], "props": [{"id": "noveny", "e": "🌱", "x": 0.6, "y": 0.66, "s": 0.12}],
     "lines": ["Eső is volt, nap is süt. Most már nő a mag!"], "prompt": "st9_erintsd_novenyt", "target": "noveny",
     "stages": ["🌱", "🌿", "🌻"], "reply": ["w_nyilik_a_virag"]},
    rep("w_nyilik_a_virag"),
    {"t": "step", "lines": ["A fű is kinőtt, szép zöld.", "Emma táblát ír a kertbe: fű."], "step": {"t": "letter", "l": "ű", "word": "fu"}},
    {"t": "say", "place": "garden", "props": [{"id": "szivarvany", "x": 0.5, "y": 0.35, "s": 0.6}], "cast": [{"id": "emma", "x": 0.25, "act": "happy"}],
     "lines": ["st18_szivarvany"]},
    ask("Mi van az égen?", "Szivárvány."),
    {"t": "say", "place": "garden", "props": [{"id": "viragzik", "x": 0.5, "y": 0.48, "s": 0.5}], "cast": [],
     "lines": ["Az egész kert felébredt.", "w_viragzik", "st18_fa_viragzik"]},
    rep("st18_fa_viragzik"),
    spell(["fu", "fa"], "Emma lerajzolja a kertet, és ráírja, mi nőtt benne.", "Rakd ki a szavakat!"),
    {"t": "reward", "lines": ["st18_kaptal_esocsepp"]},
]},

# 2 ------------------------------------------------------------------ Vihar van
{"id": "ch18_vihar", "beats": [
    # Goal: a storm comes – get inside, find the frightened cat, light a candle and wait until the storm is over.
    {"t": "say", "place": "garden", "night": False, "props": [{"id": "fuj_a_szel", "x": 0.5, "y": 0.48, "s": 0.5}], "cast": [],
     "lines": ["w_fuj_a_szel", "st18_szel_fuj"]},
    rep("st18_szel_fuj"),
    {"t": "say", "place": "garden", "night": True, "props": [{"id": "villamlik", "x": 0.5, "y": 0.48, "s": 0.5}], "cast": [],
     "lines": ["st18_jon_a_vihar", "w_villamlik", "st18_mennydorges"]},
    ask("Milyen az idő?", "Vihar van."),
    {"t": "say", "place": "garden", "night": True, "props": [],
     "cast": [{"id": "emma", "x": 0.3, "act": "scared"}, {"id": "cica", "x": 0.7, "act": "scared"}],
     "lines": ["Jégeső is esik!", "st18_bemegyunk"]},
    {"t": "say", "place": "bedroom", "night": True, "props": [], "cast": [{"id": "emma", "x": 0.4, "act": "scared"}],
     "lines": ["w_sotet_van", "st18_elment_az_aram", E("Hol van a cica?")]},
    {"t": "seek", "place": "bedroom", "cast": [], "props": [], "lines": ["A cica megijedt, és elbújt. Keresd meg!"],
     "spots": [{"e": "🪑", "x": 0.2, "y": 0.7, "s": 0.26}, {"e": "🛏️", "x": 0.52, "y": 0.72, "s": 0.34, "hide": "cica"},
               {"e": "🧺", "x": 0.82, "y": 0.74, "s": 0.24, "hide": "maci"}], "order": ["cica"], "say": {"cica": "st_miau"}},
    ask("Hol volt a cica?", "Az ágy alatt."),
    {"t": "tap", "place": "bedroom", "night": True, "cast": [{"id": "papa", "x": 0.25}], "props": [{"id": "gyertya", "x": 0.62, "y": 0.5, "s": 0.26}],
     "lines": [P("st18_hozok_gyertyat")], "prompt": "st18_gyujtsuk_meg", "target": "gyertya", "reply": ["st18_mar_nem_felunk"]},
    rep("st18_mar_nem_felunk"),
    trace("szel", P("Amíg várunk, rajzoljunk a gyertyánál!"), "Mi fúj odakint? Írd le: szél!"),
    {"t": "say", "place": "bedroom", "night": True, "props": [{"id": "eltorik_a_tukor", "x": 0.6, "y": 0.5, "s": 0.36}],
     "cast": [{"id": "cica", "x": 0.22, "act": "scared"}],
     "lines": ["Bumm! Megint dörög.", "st18_cica_meglokte", "w_eltorik_a_tukor", "st18_ne_nyulj_uveg"]},
    rep("Ne nyúlj hozzá, éles!"),
    {"t": "say", "place": "bathroom", "night": True, "props": [{"id": "csopog_a_csap", "x": 0.6, "y": 0.5, "s": 0.36}], "cast": [{"id": "papa", "x": 0.22}],
     "lines": ["Csöpp, csöpp! Ez nem az eső.", "w_csopog_a_csap"]},
    ask("Ki javítja meg a csapot?", "st18_papa_javit"),
    {"t": "say", "place": "garden", "night": False, "props": [{"id": "vilagos_van", "x": 0.5, "y": 0.48, "s": 0.5}], "cast": [],
     "lines": ["w_vilagos_van", "st18_vege_vihar"]},
    rep("st18_vege_vihar"),
    spell("vihar", "Emma lerajzolja a vihart, hogy megmutassa mamának.", "Írd a kép alá: vihar!"),
    {"t": "reward", "lines": ["st18_kaptal_felho"]},
]},

# 3 ------------------------------------------------------------------ Nyár
{"id": "ch18_nyar", "beats": [
    # Goal: Emma wants to swim at the beach – pack the bag, call papa and mama, cool off on the way, swim until sunset.
    {"t": "say", "place": "mountain", "props": [{"id": "napkelte", "x": 0.5, "y": 0.4, "s": 0.5}], "cast": [], "lines": ["st18_koran_reggel"]},
    {"t": "say", "place": "bedroom", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "cica", "x": 0.72}],
     "lines": ["st18_nyar_van", "w_szep_ido_van", E("st18_strandra")]},
    ask("Milyen évszak van?", "st18_nyar_van"),
    {"t": "home", "place": "bedroom", "cast": [{"id": "emma", "x": 0.86, "sz": 0.62}], "props": [{"id": "kezipoggyasz", "x": 0.45, "y": 0.6, "s": 0.34}],
     "lines": ["st6_mit_viszunk"], "items": ["furdoruha", "napolaj", "napszemuveg", "rovidnadrag"], "ask": True, "target": "kezipoggyasz"},
    spell("nyar", "Ez a nyári táskánk. Írjuk rá!", "Rakd ki: nyár!"),
    {"t": "say", "place": "park", "props": [], "cast": [{"id": "papa", "x": 0.3}, {"id": "mama", "x": 0.72}],
     "lines": ["Szólunk papának és mamának. Ők a parkban vannak.", "st18_teniszeznek", "st18_kocog"]},
    ask("Mit csinál papa és mama?", "Teniszeznek."),
    rep("Gyertek a strandra!", lines=["Hívjuk őket, hogy jöjjenek velünk!", "mondd", "Gyertek a strandra!"]),
    {"t": "say", "place": "garden", "props": [{"id": "viragzik_a_tok", "x": 0.5, "y": 0.48, "s": 0.5}], "cast": [],
     "lines": [P("Megyünk már!"), "Együtt indulunk a strandra. A kertek mellett megyünk.", "w_viragzik_a_tok", "st18_tok_osszel"]},
    {"t": "say", "place": "forest", "props": [{"id": "folyik_a_patak_vize", "x": 0.5, "y": 0.48, "s": 0.5}], "cast": [],
     "lines": ["Nagyon meleg van! Megállunk az erdőben.", "w_folyik_a_patak_vize", "st18_patakban"]},
    rep("st18_patakban"),
    {"t": "say", "place": "beach", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "cica", "x": 0.72}],
     "lines": ["Megérkeztünk a strandra! Kinyitjuk a táskát.", "Emma felveszi a fürdőruhát. Egész nap fürdünk!"]},
    find("beach", ["napkelte", "naplemente", "ejjel"], "st18_mikor_megy_le", "naplemente", ["st18_jo_ejt_nap"],
         lines=["Sokat játszottunk. Már késő van.", "st18_napszakok"]),
    rep("Jó éjt, nap!"),
    trace("nap", "Emma képeslapot ír nagypapának a strandról.", "Rajzolj rá napot, és írd alá: nap!"),
    ask("Hol voltunk ma?", "A strandon."),
    {"t": "reward", "lines": ["st18_kaptal_nyari"]},
]},

# 4 ------------------------------------------------------------------ Ősz
{"id": "ch18_osz", "beats": [
    # Goal: an autumn walk turns cold – find the cat in the fog, dress warmly, get home and warm up by the fire with tea.
    {"t": "say", "place": "forest", "props": [{"id": "kod_van", "x": 0.5, "y": 0.48, "s": 0.5}], "cast": [],
     "lines": ["st18_osz_van", "w_leszall_a_kod"]},
    ask("Milyen az idő reggel?", "w_kod_van"),
    {"t": "tap", "place": "forest", "props": [{"id": "kod_van", "x": 0.5, "y": 0.3, "s": 0.4}],
     "cast": [{"id": "emma", "x": 0.2, "act": "sad"}, {"id": "cica", "x": 0.82, "sz": 0.6}],
     "lines": [E("st18_semmit_nem_latok")], "prompt": "st_erintsd_cicat", "target": "cica", "reply": [C("Miau! Itt vagyok!")]},
    rep("Itt vagyok!"),
    trace("osz", "Emma talál egy szép sárga levelet. Beragasztja a füzetébe.", "Írd alá, mikor találta: ősz!"),
    {"t": "say", "place": "garden", "props": [{"id": "erik_a_szolo", "x": 0.5, "y": 0.48, "s": 0.5}], "cast": [],
     "lines": ["Hazafelé megnézzük a kertet.", "w_erik_a_szolo", "st18_szuret_mar_volt"]},
    {"t": "drag", "place": "park", "props": [], "cast": [{"id": "emma", "x": 0.72, "act": "sad"}],
     "lines": ["Hideg lett, és fúj a szél. Emma fázik!"], "prompt": "st_add_ra_sapka", "items": ["sapka", "cipo", "zokni"], "answer": "sapka", "to": "emma",
     "then": {"cast": {"emma": {"wear": ["sapka"], "act": "idle"}}}, "reply": ["ltop_sapka"]},
    {"t": "drag", "prompt": "st_add_ra_sal", "items": ["kabat", "sal", "sapka"], "answer": "sal", "to": "emma",
     "then": {"cast": {"emma": {"wear": ["sapka", "sal"], "act": "happy"}}}, "reply": ["ltop_sal"]},
    ask("ltopmit_ruha", "Sapkát és sálat."),
    {"t": "say", "place": "park", "props": [{"id": "esernyo", "x": 0.6, "y": 0.4, "s": 0.34}],
     "cast": [{"id": "emma", "x": 0.25, "act": "surprised", "wear": ["sapka", "sal"]}], "lines": ["st18_esernyo_szel", "st18_elszakadt"]},
    {"t": "say", "place": "desk", "props": [], "cast": [{"id": "papa", "x": 0.3}, {"id": "emma", "x": 0.72, "act": "happy"}],
     "lines": [P("st18_megjavitom")]},
    {"t": "say", "place": "gate", "props": [{"id": "fustol_a_kemeny", "x": 0.5, "y": 0.48, "s": 0.5}], "cast": [],
     "lines": ["Kész az esernyő! De kint már sötétedik.", "w_fustol_a_kemeny", "st18_hideg_este"]},
    rep("st18_hideg_este"),
    {"t": "say", "place": "bedroom", "props": [{"id": "eg_a_tuz", "x": 0.5, "y": 0.48, "s": 0.5}], "cast": [], "lines": ["w_eg_a_tuz"]},
    spell("tuz", "Vigyázz, a tűz forró! Papa táblát tesz a kandallóra.", "Rakd ki: tűz!"),
    {"t": "say", "place": "kitchen", "props": [{"id": "forr_a_viz", "x": 0.5, "y": 0.48, "s": 0.5}], "cast": [],
     "lines": ["A tűz mellett jólesik egy meleg ital.", "w_forr_a_viz", "st18_teat_fozunk"]},
    ask("Mit főzünk?", "st18_teat_fozunk"),
    rep("w_forr_a_viz"),
    {"t": "reward", "lines": ["st18_kaptal_oszi_sal"]},
]},

# 5 ------------------------------------------------------------------ Boldog születésnapot!
{"id": "ch18_szulinap", "beats": [
    # Goal: Emma's birthday party – lay the table, bring the cake, blow out the candles, open the present, say thanks.
    {"t": "say", "place": "dining", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "mama", "x": 0.72}],
     "lines": [M("st18_ma_szulinap")]},
    ask(M("Mit kérsz a születésnapodra?"), "Tortát kérek."),
    {"t": "say", "lines": [M("Jönnek a vendégek!"), M("st18_teritsunk_meg")]},
    {"t": "cook", "into": "talca", "mix": False, "steps": [{"item": "tanyer", "n": 2, "line": "fz_teritek_1"}, {"item": "pohar", "n": 2, "line": "fz_teritek_2"},
                                                            {"item": "kanal", "n": 2, "line": "fz_teritek_3"}]},
    {"t": "say", "place": "dining", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "mama", "x": 0.72}],
     "lines": ["st18_megteritettunk", M("Már csak egy dolog hiányzik. Mi az?")]},
    trace("torta", "Írd fel mama listájára: torta!"),
    {"t": "say", "place": "dining", "props": [{"id": "torta", "x": 0.6, "y": 0.4, "s": 0.42}], "cast": [{"id": "emma", "x": 0.18, "sz": 0.62, "act": "happy"}],
     "lines": ["st18_itt_a_torta"]},
    rep("Itt a torta!"),
    {"t": "pet", "place": "dining", "props": [], "cast": [{"id": "gyertya", "x": 0.5, "sz": 0.5}], "lines": ["w_boldog_szuletesnapot"],
     "prompt": "st18_fujd_el", "who": "gyertya", "times": 3, "reply": ["st18_kivansag"]},
    rep("w_boldog_szuletesnapot"),
    {"t": "say", "place": "dining", "props": [{"id": "ajandek", "x": 0.6, "y": 0.55, "s": 0.3}], "cast": [{"id": "papa", "x": 0.25}],
     "lines": [P("st18_ajandekozunk")]},
    {"t": "tap", "place": "dining", "cast": [{"id": "emma", "x": 0.25, "act": "happy"}], "props": [{"id": "ajandek", "x": 0.62, "y": 0.55, "s": 0.3}],
     "lines": ["st18_razd_meg"], "prompt": "st18_bontsd_ki", "target": "ajandek", "reply": ["st18_elszakad_papir", "st18_gyongy"]},
    ask("Mi volt az ajándékban?", "Egy nyaklánc."),
    spell(["papa", "mama"], E("Köszönöm! Nagyon szép!"), "Emma köszönőkártyát ír. Rakd ki, kinek!"),
    {"t": "say", "place": "dining", "props": [{"id": "pezsgo", "x": 0.6, "y": 0.55, "s": 0.3}], "cast": [{"id": "emma", "x": 0.22, "act": "happy"}],
     "lines": ["st18_koccintunk"]},
    rep("Egészségedre!"),
    ask("Kinek van ma születésnapja?", "Emmának."),
    {"t": "reward", "lines": ["st18_kaptal_korona"]},
]},

# 6 ------------------------------------------------------------------ Tél és Mikulás
{"id": "ch18_tel", "beats": [
    # Goal: winter joys – build a snowman, then write to Mikulás for a teddy and find it in the boot next morning.
    {"t": "say", "place": "winter", "night": False, "props": [{"id": "hideg_van", "x": 0.5, "y": 0.48, "s": 0.5}], "cast": [],
     "lines": ["st18_tel_van", "w_hideg_van", "Holnap jön a Mikulás! Emma alig várja."]},
    ask("Milyen évszak van?", "st18_tel_van"),
    {"t": "say", "place": "winter", "props": [{"id": "hull_a_ho", "x": 0.5, "y": 0.48, "s": 0.5}], "cast": [],
     "lines": ["w_hull_a_ho", "st18_minden_feher"]},
    rep("w_esik_a_ho"),
    {"t": "grow", "place": "snow", "cast": [{"id": "emma", "x": 0.18, "wear": ["sapka", "sal", "kesztyu"]}, {"id": "cica", "x": 0.85, "sz": 0.7, "wear": ["sal"]}],
     "props": [{"id": "snowman", "e": "⚪", "x": 0.52, "y": 0.58, "s": 0.12}], "lines": ["Sok hó esett. Estig még sokat kell várni. Menjünk ki!", "st18_hoembert_epitunk"],
     "prompt": "st_erintsd_havat", "target": "snowman", "stages": ["⚪", "⛄", "☃️"],
     "then": {"cast": {"emma": {"act": "happy"}, "cica": {"act": "happy"}}}, "reply": ["w_hoember"]},
    trace("tel", "Emma az ujjával a hóba ír a hóember mellé.", "Írd le: tél!"),
    {"t": "say", "place": "snow", "props": [], "cast": [{"id": "papa", "x": 0.3}, {"id": "emma", "x": 0.72, "act": "surprised"}],
     "lines": ["Papa is kijön a hóba.", "st18_papa_sielni", "st18_elcsuszik"]},
    ask("Mit csinál papa?", "st18_papa_sielni"),
    {"t": "say", "place": "bedroom", "night": True, "props": [{"id": "csizma", "x": 0.6, "y": 0.62, "s": 0.24}],
     "cast": [{"id": "emma", "x": 0.25, "act": "happy"}], "lines": ["Este lett. Holnap jön a Mikulás!", "st18_csizmat_kitesszuk"]},
    spell("maci", "Emma levelet ír a Mikulásnak. Mit kér tőle?", "Rakd ki: maci!"),
    {**find("bedroom", ["virgacs", "szaloncukor", "mikulas"], "st18_ki_hozta_ajandekot", "mikulas", ["st18_mikulas_hozta"],
            lines=["st18_mikulas_jott"]), "night": False},
    rep("st18_mikulas_jott"),
    ask("Ki hozta a szaloncukrot?", "A Mikulás hozta."),
    {"t": "say", "place": "bedroom", "night": False, "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "maci", "x": 0.7}],
     "lines": ["A csizmában egy maci is van! Éppen azt kérte Emma.", E("Köszönöm, Mikulás!")]},
    rep("Köszönöm, Mikulás!"),
    {"t": "reward", "lines": ["st18_kaptal_hopehely"]},
]},

# 7 ------------------------------------------------------------------ Boldog karácsonyt!
{"id": "ch18_karacsony", "beats": [
    # Goal: everyone gets a present under the tree – decorate it, Emma opens hers, then makes a calendar as her gift.
    {"t": "say", "place": "ballroom_c", "night": False, "props": [{"id": "karacsonyfa", "x": 0.5, "y": 0.45, "s": 0.6}],
     "cast": [{"id": "emma", "x": 0.12, "act": "happy"}, {"id": "mama", "x": 0.9, "sz": 0.8}],
     "lines": ["st18_karacsony_este", M("st18_diszitsuk"), M("Ha kész a fa, jöhetnek az ajándékok!")]},
    rep("st18_diszitsuk"),
    {"t": "say", "place": "ballroom_c", "props": [], "cast": pics("disz", "szaloncukor", "gyertya"),
     "lines": ["Mama hoz egy dobozt. Mi van benne?", M("Dísz, szaloncukor és gyertya.")]},
    {"t": "drag", "place": "ballroom_c", "props": [], "cast": [{"id": "karacsonyfa", "x": 0.72, "sz": 0.65}], "lines": [],
     "prompt": "st18_mi_kerul_a_fara", "items": ["disz", "kalapacs", "pocsolya"], "answer": "disz", "to": "karacsonyfa", "reply": ["st18_szep_a_fa"]},
    ask("Milyen a fa?", "Nagyon szép."),
    trace("cica", "A fa alá tesszük az ajándékokat. Ez a cicáé.", "Írd rá a kártyára: cica!"),
    {"t": "say", "place": "ballroom_c", "props": [],
     "cast": [{"id": "mama", "x": 0.2, "sz": 0.8}, {"id": "papa", "x": 0.45, "sz": 0.8}, {"id": "emma", "x": 0.7, "act": "happy"}, {"id": "cica", "x": 0.9, "sz": 0.6}],
     "lines": ["Kész a fa, jöhetnek az ajándékok!", P("Ez a tiéd, Emma! Egy kirakó."), P("Rakd ki! Mi van a képen?")]},
    {"t": "puzzle", "pic": "pz_ch18_karacsony", "name": "karacsonyfa"},
    ask("Mit kapott Emma?", "Egy kirakót."),
    {"t": "say", "place": "ballroom_c", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "cica", "x": 0.75, "sz": 0.6}],
     "lines": [E("Én is adok ajándékot! Naptárt rajzolok az egész évről.")]},
    find("winter", ["sut_a_nap", "esik_a_ho", "esik_az_eso"], "st18_milyen_ido_karacsony", "esik_a_ho", ["w_esik_a_ho"],
         lines=["Mit rajzoljon a télhez? Emma kinéz az ablakon."]),
    find("garden", ["szivarvany", "hoember", "naplemente"], "st18_mi_volt_eso_utan", "szivarvany", ["st18_szivarvany"],
         lines=["És a tavaszhoz? Emma visszagondol."]),
    ask("Mi volt az égen eső után?", "Szivárvány."),
    spell(["tel", "nyar", "osz"], "Kész a rajz. Már csak az évszakok neve hiányzik.", "Rakd ki az évszakokat!"),
    {"t": "say", "place": "ballroom_c", "props": [],
     "cast": [{"id": "mama", "x": 0.2, "sz": 0.8}, {"id": "papa", "x": 0.45, "sz": 0.8}, {"id": "emma", "x": 0.7, "act": "happy"}, {"id": "cica", "x": 0.9, "sz": 0.6}],
     "lines": [E("Tessék! Ezt nektek rajzoltam."), M("Köszönjük, Emma! Nagyon szép."), "w_boldog_karacsonyt", "st18_egesz_ev"]},
    rep("w_boldog_karacsonyt"),
    {"t": "say", "place": "bedroom", "night": True, "props": [], "cast": [{"id": "emma", "x": 0.35, "act": "sleep"}, {"id": "cica", "x": 0.7, "act": "sleep"}],
     "lines": ["st18_vege_kaland", "st18_jo_ejt"]},
    rep("st18_jo_ejt"),
    {"t": "reward", "lines": ["st18_kaptal_karacsonyi"]},
]},
]
