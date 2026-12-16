# Chapter 1 – "Emma hercegnő és Cica", rewritten as connected stories.
#
# Rules every lesson follows (see README.md):
#  * one story from the first beat to the reward; each beat answers or follows from the one before;
#  * every question is answered on the next beat (find/drag/ask), never left hanging;
#  * 3-4 "say it after me" (repeat) and 2-3 spoken answers (ask) per lesson;
#  * at least two writing moments (spell / trace / letter) that the story needs;
#  * one game that fits the story, a different kind in each lesson of the chapter.
#
# A line is an existing audio key (e.g. "st_kastely") or new Hungarian text, which the build
# voices and packs. {"k": ..., "who": "papa"} makes a character say it.

E = lambda t: {"k": t, "who": "emma"}
P = lambda t: {"k": t, "who": "papa"}
M = lambda t: {"k": t, "who": "mama"}
C = lambda t: {"k": t, "who": "cica"}
K = lambda t: {"k": t, "who": "kutya"}


def rep(text, **kw):
    return {"t": "repeat", "lines": ["mondd", text], "clip": text, **kw}


def ask(q, a, **kw):
    return {"t": "ask", "lines": [q], "clip": a, **kw}


LESSONS = [
# 1 ------------------------------------------------------------------ Hol van a cica?
{"id": "csalad", "beats": [
    {"t": "tap", "place": "gate", "cast": [], "props": [{"id": "gate", "x": 0.5, "y": 0.4, "s": 0.6}],
     "lines": ["st_kastely"], "prompt": "st_nyisd_kaput", "target": "gate"},
    {"t": "meet", "place": "hall", "props": [], "cast": [{"id": "papa", "x": 0.2}, {"id": "emma", "x": 0.5}, {"id": "mama", "x": 0.8}],
     "lines": ["A nagyteremben a család várja Emmát. Ki kicsoda?"], "prompt": "st_erintsd_meg", "who": ["papa", "emma", "mama"],
     "say": {"papa": "st_papa_kiraly", "mama": "st_mama_kiralyno", "emma": "lnev_emma"}, "act": "wave"},
    ask("Ki a király?", "Papa a király."),
    rep("Papa a király."),
    {"t": "say", "cast": [{"id": "papa", "x": 0.2}, {"id": "emma", "x": 0.5, "act": "sad"}, {"id": "mama", "x": 0.8}],
     "lines": [{"k": "st_hol_cica", "who": "emma"}, "st_keressuk"]},
    {"t": "tap", "place": "throne", "cast": [{"id": "emma", "x": 0.25}, {"id": "papa", "x": 0.7}], "props": [],
     "lines": ["st_kerdezzuk_papat"], "prompt": "st_erintsd_papat", "target": "papa",
     "reply": [{"k": "st_papa_lattad", "who": "emma"}, {"k": "st_papa_nem", "who": "papa"}, P("Kérdezd meg a kutyát!")]},
    {"t": "seek", "place": "hall", "cast": [], "props": [], "lines": ["A kutya elbújt. Hol van a kutya?"],
     "spots": [{"e": "🛋️", "x": 0.22, "y": 0.7, "s": 0.3}, {"e": "🪴", "x": 0.78, "y": 0.68, "s": 0.26, "hide": "maci"},
               {"e": "🧺", "x": 0.5, "y": 0.74, "s": 0.24, "hide": "kutya"}], "order": ["kutya"], "say": {}},
    {"t": "say", "cast": [{"id": "emma", "x": 0.25}, {"id": "kutya", "x": 0.7, "act": "happy"}], "props": [],
     "lines": [E("Kutya, láttad a cicát?"), {"k": "st_kutya_konyha", "who": "kutya"}]},
    ask("Hol van a cica?", "A konyhában."),
    {"t": "step", "lines": [E("Köszönöm, kutya!"), "Írjuk le a nevét: kutya!"], "step": {"t": "trace", "word": "kutya"}},
    {"t": "say", "place": "kitchen", "cast": [{"id": "emma", "x": 0.28}, {"id": "cica", "x": 0.72, "act": "sad"}], "props": [],
     "lines": ["st_itt_cica", "st_cica_ehes"]},
    {"t": "drag", "lines": ["st_mit_iszik"], "prompt": "st_adj_neki_inni", "items": ["tej", "alma", "kenyer"], "answer": "tej", "to": "cica",
     "then": {"cast": {"cica": {"act": "drink"}}}, "reply": [{"k": "st_koszonom_emma", "who": "cica"}]},
    ask("Mit iszik a cica?", "A cica tejet iszik."),
    {"t": "say", "lines": [E("Írjuk rá a cica nevét a tálkájára!")]},
    {"t": "step", "lines": ["Most írd rá a nevét: cica!"], "step": {"t": "trace", "word": "cica"}},
    {"t": "pet", "cast": [{"id": "emma", "x": 0.28}, {"id": "cica", "x": 0.72, "act": "happy"}], "lines": [C("Miau! Ez az én tálkám!")],
     "prompt": "st_simogasd", "who": "cica", "times": 3, "then": {"cast": {"cica": {"act": "happy"}}}},
    rep("cica"),
    {"t": "tap", "place": "bedroom", "night": False, "cast": [{"id": "emma", "x": 0.3}, {"id": "cica", "x": 0.62}],
     "props": [{"id": "lamp", "x": 0.86, "y": 0.42, "s": 0.2}], "lines": ["st_cica_almos"], "prompt": "st_kapcsold", "target": "lamp",
     "then": {"night": True, "cast": {"cica": {"act": "sleep"}, "emma": {"act": "sleep"}}}, "reply": ["st_jo_ejt_cica"]},
    rep("st_jo_ejt_cica"),
    {"t": "reward", "lines": ["st_kaptal_korona"]},
]},

# 2 ------------------------------------------------------------------ Reggel a kastélyban
{"id": "csinal", "beats": [
    # Story: breakfast is ready, but papa's chair is empty. Emma has to wake him so the family can eat together.
    {"t": "tap", "place": "bedroom", "night": True, "cast": [{"id": "emma", "x": 0.3, "act": "sleep"}, {"id": "cica", "x": 0.65, "act": "sleep"}], "props": [{"id": "curtain", "x": 0.84, "y": 0.22, "s": 0.22}],
     "lines": ["Reggel van, de a szobában még sötét van."], "prompt": "st_huzd_el", "target": "curtain",
     "then": {"night": False, "cast": {"emma": {"act": "happy"}, "cica": {"act": "happy"}}}, "reply": ["st_jo_reggelt"]},
    rep("st_jo_reggelt"),
    {"t": "say", "props": [], "cast": [{"id": "emma", "x": 0.3}, {"id": "cica", "x": 0.65}],
     "lines": [C("Miau! Éhes vagyok!"), E("Én is éhes vagyok. Menjünk reggelizni!")]},
    {"t": "say", "place": "dining", "cast": [{"id": "emma", "x": 0.3}, {"id": "mama", "x": 0.7}], "props": [],
     "lines": [M("Jó reggelt! Kész a reggeli."), M("Tedd ki a névkártyákat, kérlek! Ki hol ül?")]},
    {"t": "step", "lines": ["Ez mama helye. Írd le: mama!"], "step": {"t": "trace", "word": "mama"}},
    {"t": "step", "lines": ["Ez papa helye. Írd le: papa!"], "step": {"t": "trace", "word": "papa"}},
    {"t": "say", "place": "dining", "cast": [{"id": "emma", "x": 0.3, "act": "sad"}, {"id": "mama", "x": 0.7}],
     "lines": [E("Papa széke üres! Hol van papa?"), M("Papa még alszik. Ébreszd fel, kérlek!")]},
    ask("Ki alszik még?", "lal_papa_alszik"),
    {"t": "pet", "place": "throne", "cast": [{"id": "emma", "x": 0.3}, {"id": "papa", "x": 0.7, "act": "sleep"}],
     "lines": ["Papa a trónon alszik. Hrrr, hrrr!"], "prompt": "st_ebreszd", "who": "papa", "times": 3,
     "then": {"cast": {"papa": {"act": "sleep"}}}, "reply": [P("Hrrr... Még alszom...")]},
    {"t": "say", "cast": [{"id": "emma", "x": 0.3, "act": "sad"}, {"id": "papa", "x": 0.7, "act": "sleep"}],
     "lines": [E("Papa nem ébred fel!"), "A kutya nagyon hangos. Hívjuk ide a kutyát!"]},
    rep("Gyere, kutya!"),
    {"t": "say", "cast": [{"id": "emma", "x": 0.18, "act": "happy"}, {"id": "kutya", "x": 0.45, "act": "run"}, {"id": "papa", "x": 0.75, "act": "happy"}],
     "lines": ["lal_kutya_fut", K("Vau! Vau! Vau!"), P("Jaj! Felébredtem! Jó reggelt!")]},
    ask("Ki ébresztette fel papát?", "A kutya."),
    {"t": "count", "place": "dining", "cast": [{"id": "emma", "x": 0.2}, {"id": "mama", "x": 0.5}, {"id": "papa", "x": 0.8}],
     "lines": [P("Itt a névkártyám! Éhes vagyok. Két almát kérek.")], "prompt": "st_tedd_tanyerra", "item": "alma", "to": "papa", "n": 2,
     "then": {"cast": {"papa": {"act": "eat"}}}, "reply": ["lal_papa_eszik"]},
    ask("Hány almát eszik papa?", "Két almát."),
    {"t": "drag", "lines": [M("Én szomjas vagyok. Tejet kérek!")], "prompt": "Adj mamának tejet!", "items": ["tej", "alma", "kenyer"], "answer": "tej", "to": "mama",
     "then": {"cast": {"mama": {"act": "drink"}}}, "reply": [M("Köszönöm, Emma!")]},
    ask("Mit csinál mama?", "lal_mama_iszik"),
    {"t": "say", "cast": [{"id": "emma", "x": 0.15, "act": "eat"}, {"id": "mama", "x": 0.4, "act": "drink"}, {"id": "papa", "x": 0.65, "act": "eat"}, {"id": "cica", "x": 0.88, "act": "eat"}],
     "lines": ["Most már mindenki az asztalnál ül.", P("Jó étvágyat!")]},
    rep("Jó étvágyat!"),
    {"t": "say", "place": "hall", "cast": [{"id": "emma", "x": 0.15, "act": "dance"}, {"id": "papa", "x": 0.4, "act": "sing"}, {"id": "mama", "x": 0.62, "act": "dance"}, {"id": "cica", "x": 0.85, "act": "dance"}],
     "lines": ["Papa jóllakott, és jókedve van.", "lal_papa_enekel", "st_szol_a_zene"]},
    rep("st_mindenki_tancol"),
    {"t": "reward", "lines": ["st_kaptal_ruha"]},
]},

# 3 ------------------------------------------------------------------ Levél a királynőnek
{"id": "betu_ma", "beats": [
    {"t": "say", "place": "bedroom", "cast": [{"id": "mama", "x": 0.6, "act": "sad"}], "props": [],
     "lines": ["Mama szomorú. Messze kell utaznia."]},
    {"t": "say", "place": "desk", "cast": [{"id": "emma", "x": 0.3}, {"id": "cica", "x": 0.7}], "props": [{"id": "level", "x": 0.5, "y": 0.3, "s": 0.22}],
     "lines": ["st_level_mama", C("Mit írunk bele?"), E("Azt, hogy: mama!")]},
    {"t": "step", "lines": ["st_m_mama"], "step": {"t": "letter", "l": "m", "word": "mama"}},
    rep("mama"),
    {"t": "step", "lines": ["st_a_alma"], "step": {"t": "letter", "l": "a", "word": "alma"}},
    {"t": "step", "lines": ["Most rakd ki az egész szót: mama!"], "step": {"t": "spell", "words": ["mama"], "n": 1}},
    {"t": "say", "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "cica", "x": 0.7}],
     "lines": [C("Szép levél! Olvassuk fel tapsolva!")]},
    {"t": "step", "lines": ["Tapsoljunk!"], "step": {"t": "clap", "words": ["mama", "maci", "alma"], "n": 2}},
    ask("Kinek írt levelet Emma?", "Mamának."),
    {"t": "drag", "place": "corridor", "cast": [{"id": "emma", "x": 0.3}, {"id": "cica", "x": 0.7}],
     "lines": ["st_cica_viszi"], "prompt": "st_add_cicanak", "items": ["level"], "answer": "level", "to": "cica",
     "then": {"cast": {"cica": {"act": "run"}}}, "reply": [C("Viszem már!")]},
    {"t": "say", "place": "bedroom", "cast": [{"id": "mama", "x": 0.4, "act": "happy"}, {"id": "cica", "x": 0.75, "act": "happy"}],
     "lines": [M("Egy levél! Mi van benne? Mama!"), M("Nagyon szép!")]},
    rep("Nagyon szép!"),
    {"t": "pet", "cast": [{"id": "emma", "x": 0.2}, {"id": "mama", "x": 0.5, "act": "happy"}, {"id": "cica", "x": 0.8}],
     "lines": [{"k": "st_koszi_mama", "who": "mama"}], "prompt": "st_olelj", "who": "mama", "times": 1, "then": {"cast": {"mama": {"act": "happy"}}}},
    ask("Ki vitte a levelet?", "A cica vitte."),
    rep("Szeretlek, mama!"),
    {"t": "reward", "lines": ["st_kaptal_cipo"]},
]},

# 4 ------------------------------------------------------------------ Levél a királynak
{"id": "betu_pe", "beats": [
    {"t": "say", "place": "desk", "cast": [{"id": "emma", "x": 0.3}, {"id": "cica", "x": 0.7}], "props": [{"id": "level", "x": 0.5, "y": 0.3, "s": 0.22}],
     "lines": ["st_level_papa", E("Ráírom: papa!")]},
    {"t": "step", "lines": ["st_p_papa"], "step": {"t": "letter", "l": "p", "word": "papa"}},
    rep("papa"),
    {"t": "step", "lines": ["És alá írom a nevemet.", "st_e_emma"], "step": {"t": "letter", "l": "e", "word": "emma"}},
    {"t": "step", "lines": ["Rakd ki a szavakat!"], "step": {"t": "spell", "words": ["papa", "emma"], "n": 2}},
    {"t": "say", "place": "desk", "cast": [{"id": "emma", "x": 0.3}, {"id": "kutya", "x": 0.7, "act": "run"}],
     "lines": ["Jaj! A kutya beszaladt.", "A kutya széttépte a levelet!"]},
    {"t": "say", "cast": [{"id": "emma", "x": 0.3, "act": "sad"}, {"id": "kutya", "x": 0.7, "act": "sad"}],
     "lines": [K("Bocsánat, Emma!"), E("Semmi baj. Rakjuk össze!")]},
    {"t": "puzzle", "pic": "pz_betu_pe", "name": "level"},
    ask("Mit csinált a kutya?", "Széttépte a levelet."),
    {"t": "step", "lines": ["Tapsoljunk!"], "step": {"t": "clap", "words": ["papa", "emma", "mama"], "n": 2}},
    {"t": "drag", "place": "corridor", "cast": [{"id": "emma", "x": 0.3}, {"id": "cica", "x": 0.7}],
     "lines": ["st_cica_viszi"], "prompt": "st_add_cicanak", "items": ["level"], "answer": "level", "to": "cica",
     "then": {"cast": {"cica": {"act": "run"}}}, "reply": []},
    {"t": "say", "place": "throne", "cast": [{"id": "papa", "x": 0.45, "act": "happy"}, {"id": "cica", "x": 0.78}],
     "lines": [P("Levél nekem? Itt van: papa!")]},
    ask("Kinek szól a levél?", "Papának."),
    {"t": "pet", "cast": [{"id": "emma", "x": 0.2}, {"id": "papa", "x": 0.5, "act": "happy"}, {"id": "cica", "x": 0.8}],
     "lines": [{"k": "st_papa_koszi", "who": "papa"}], "prompt": "st_olelj_papa", "who": "papa", "times": 1, "then": {"cast": {"papa": {"act": "happy"}}}},
    rep("Szeretlek, papa!"),
    {"t": "reward", "lines": ["st_kaptal_nyaklanc"]},
]},

# 5 ------------------------------------------------------------------ A cica eltévedt
{"id": "olvas", "beats": [
    {"t": "say", "place": "corridor", "cast": [{"id": "cica", "x": 0.5, "act": "sad"}], "props": [],
     "lines": ["st_eltevedt", C("Melyik ajtó kié? Nem tudok olvasni!"), "st_segits_olvasd"]},
    {"t": "find", "doors": True, "props": [{"id": "papa", "word": "PAPA", "x": 0.18, "y": 0.42, "s": 0.3}, {"id": "mama", "word": "MAMA", "x": 0.5, "y": 0.42, "s": 0.3, "act": "sleep"}, {"id": "emma", "word": "EMMA", "x": 0.82, "y": 0.42, "s": 0.3}], "prompt": "st_cica_mamahoz", "answer": "mama", "reply": ["Mama alszik.", "st_pszt"]},
    ask("Mit csinál mama?", "Mama alszik."),
    {"t": "find", "doors": True, "props": [{"id": "emma", "word": "EMMA", "x": 0.18, "y": 0.42, "s": 0.3}, {"id": "mama", "word": "MAMA", "x": 0.5, "y": 0.42, "s": 0.3}, {"id": "papa", "word": "PAPA", "x": 0.82, "y": 0.42, "s": 0.3}], "prompt": "st_cica_papahoz", "answer": "papa", "reply": ["Ez papa."]},
    {"t": "find", "doors": True, "props": [{"id": "mama", "word": "MAMA", "x": 0.18, "y": 0.42, "s": 0.3}, {"id": "emma", "word": "EMMA", "x": 0.5, "y": 0.42, "s": 0.3}, {"id": "papa", "word": "PAPA", "x": 0.82, "y": 0.42, "s": 0.3}], "prompt": "st_cica_emmahoz", "answer": "emma", "reply": ["st_megvan_cica"]},
    rep("Ez Emma szobája."),
    {"t": "say", "place": "bedroom", "cast": [{"id": "emma", "x": 0.3}, {"id": "cica", "x": 0.7, "act": "happy"}],
     "lines": [C("Taníts meg olvasni, Emma!"), E("Jó! Figyelj!")]},
    {"t": "step", "lines": ["st_olvass_a_cicanak"], "step": {"t": "read", "words": ["mama", "papa", "emma"], "n": 3}},
    {"t": "say", "lines": [C("Most írjunk az én ajtómra is!")]},
    {"t": "step", "lines": ["Rakd ki: cica!"], "step": {"t": "spell", "words": ["cica"], "n": 1}},
    {"t": "step", "lines": ["Olvasd el, és mutasd meg!"], "step": {"t": "readsent", "n": 3, "qs": [
        {"q": "lalki_alszik", "s": "lal_mama_alszik", "slot": "who"}, {"q": "lalki_alszik", "s": "lal_papa_alszik", "slot": "who"},
        {"q": "lalki_tancol", "s": "lal_emma_tancol", "slot": "who"}, {"q": "lalki_tancol", "s": "lal_mama_tancol", "slot": "who"}]}},
    ask("Ki tanult meg olvasni?", "A cica."),
    {"t": "step", "lines": [E("Megírom mamának: megvan a cica!"), "Írd le: mama!"], "step": {"t": "trace", "word": "mama"}},
    {"t": "pet", "place": "bedroom", "cast": [{"id": "emma", "x": 0.3}, {"id": "cica", "x": 0.7}], "lines": [C("Köszönöm, Emma!")],
     "prompt": "st_simogasd", "who": "cica", "times": 3, "then": {"cast": {"cica": {"act": "happy"}}}},
    rep("st_olvass_a_cicanak"),
    {"t": "reward", "lines": ["st_kaptal_tiara"]},
]},

# 6 ------------------------------------------------------------------ Emma neve
{"id": "nev", "beats": [
    {"t": "say", "place": "corridor", "cast": [{"id": "emma", "x": 0.3}, {"id": "cica", "x": 0.7}], "props": [{"id": "door", "x": 0.52, "y": 0.36, "s": 0.32}],
     "lines": ["st_nincs_nev", "st_irjuk_ra"]},
    ask("Hogy hívnak?", "Emma vagyok."),
    rep("Emma vagyok."),
    {"t": "step", "lines": ["Milyen betűvel kezdődik?", "st_e_emma"], "step": {"t": "letter", "l": "e", "word": "emma"}},
    {"t": "step", "lines": ["Rakd ki a nevét: Emma!"], "step": {"t": "spell", "words": ["emma"], "n": 1}},
    {"t": "step", "lines": ["Most írd fel az ajtóra!"], "step": {"t": "trace", "word": "emma"}},
    {"t": "tap", "place": "corridor", "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "cica", "x": 0.7}], "props": [{"id": "emmadoor", "word": "EMMA", "x": 0.52, "y": 0.36, "s": 0.3}],
     "lines": [{"k": "st_en_is", "who": "cica"}], "prompt": "st_erintsd_cicat", "target": "cica",
     "then": {"addProps": [{"id": "paw", "x": 0.68, "y": 0.2, "s": 0.09}, {"id": "sparkle", "x": 0.52, "y": 0.08, "s": 0.12}], "cast": {"cica": {"act": "happy"}}},
     "reply": [C("Ez az én nevem: egy mancs!")]},
    {"t": "say", "cast": [{"id": "emma", "x": 0.25}, {"id": "cica", "x": 0.5}, {"id": "kutya", "x": 0.78, "act": "sad"}],
     "lines": [K("És az én nevem? Én is akarok!")]},
    {"t": "step", "lines": ["Írjuk fel: kutya!"], "step": {"t": "spell", "words": ["kutya"], "n": 1}},
    {"t": "say", "cast": [{"id": "emma", "x": 0.25}, {"id": "cica", "x": 0.5}, {"id": "kutya", "x": 0.78, "act": "happy"}],
     "lines": [K("Vau! Köszönöm!")]},
    ask("Kinek az ajtaja ez?", "Ez Emma ajtaja."),
    rep("st_gyere_be"),
    {"t": "reward", "lines": ["st_kaptal_palca"]},
]},

# 7 ------------------------------------------------------------------ Esti mese
{"id": "mese", "beats": [
    {"t": "say", "place": "bedroom", "night": False, "cast": [{"id": "mama", "x": 0.25}, {"id": "emma", "x": 0.55, "act": "happy"}, {"id": "cica", "x": 0.82}], "props": [],
     "lines": [{"k": "st_mama_mesel", "who": "mama"}]},
    {"t": "say", "place": "hall", "cast": [{"id": "cica", "x": 0.5, "act": "run"}], "lines": [{"k": "st_mese_1", "who": "mama"}]},
    {"t": "seek", "place": "hall", "lines": [{"k": "st_mese_2", "who": "mama"}],
     "spots": [{"e": "🛋️", "x": 0.22, "y": 0.7, "s": 0.3, "hide": "cica"}, {"e": "🪴", "x": 0.78, "y": 0.68, "s": 0.26}, {"e": "🧺", "x": 0.5, "y": 0.74, "s": 0.24}],
     "order": ["cica"], "say": {"cica": "st_miau"}},
    ask("Hol bújt el a cica?", "A kanapé mögött."),
    {"t": "say", "place": "kitchen", "cast": [{"id": "kutya", "x": 0.3, "act": "happy"}, {"id": "cica", "x": 0.7}], "lines": [{"k": "st_mese_3", "who": "mama"}]},
    {"t": "drag", "cast": [{"id": "cica", "x": 0.6, "act": "sad"}], "lines": [{"k": "st_mese_4", "who": "mama"}], "prompt": "st_adj_neki_inni",
     "items": ["tej", "alma", "kenyer"], "answer": "tej", "to": "cica", "then": {"cast": {"cica": {"act": "drink"}}}, "reply": [{"k": "st_mese_5", "who": "mama"}]},
    {"t": "say", "place": "bedroom", "cast": [{"id": "mama", "x": 0.25}, {"id": "emma", "x": 0.55}, {"id": "cica", "x": 0.82}],
     "lines": [M("Vége a mesének. Emlékszel?")]},
    {"t": "find", "cast": [{"id": "cica", "x": 0.2}, {"id": "kutya", "x": 0.5}, {"id": "maci", "x": 0.8}], "prompt": "st_ki_bujt_el", "answer": "cica",
     "among": ["kutya", "maci"], "reply": ["st_cica_bujt_el"]},
    {"t": "find", "prompt": "st_ki_talalta", "answer": "kutya", "among": ["cica", "maci"], "reply": ["st_kutya_talalta"]},
    ask("Mit ivott a cica?", "st_cica_tejet_ivott"),
    {"t": "say", "cast": [{"id": "mama", "x": 0.25}, {"id": "emma", "x": 0.55}, {"id": "cica", "x": 0.82}],
     "lines": [M("Írjuk le a mese címét: cica!")]},
    {"t": "step", "lines": ["Írd le: cica!"], "step": {"t": "trace", "word": "cica"}},
    rep("st_cica_tejet_ivott"),
    {"t": "tap", "place": "bedroom", "night": False, "cast": [{"id": "emma", "x": 0.3}, {"id": "cica", "x": 0.62}],
     "props": [{"id": "lamp", "x": 0.86, "y": 0.42, "s": 0.2}], "prompt": "st_kapcsold", "target": "lamp",
     "then": {"night": True, "cast": {"emma": {"act": "sleep"}, "cica": {"act": "sleep"}}}, "reply": ["st_jo_ejt_mind"]},
    {"t": "step", "lines": [M("Aludj jól, Emma!"), "Kinek mondunk jó éjszakát? Rakd ki: mama!"], "step": {"t": "spell", "words": ["mama"], "n": 1}},
    rep("Jó éjszakát, mama!"),
    {"t": "reward", "lines": ["st_kaptal_haloing"]},
]},
]
