# Chapter 7 – "Hogy érzed magad?", rewritten as connected stories (rules: see README.md).
# New letters: V (lesson 3, vidám) and S (lesson 5, só).

E = lambda t: {"k": t, "who": "emma"}
P = lambda t: {"k": t, "who": "papa"}
M = lambda t: {"k": t, "who": "mama"}
C = lambda t: {"k": t, "who": "cica"}
K = lambda t: {"k": t, "who": "kutya"}
Mc = lambda t: {"k": t, "who": "maci"}


def rep(text, **kw):
    return {"t": "repeat", "lines": ["mondd", text], "clip": text, **kw}


def ask(q, a, **kw):
    return {"t": "ask", "lines": [q], "clip": a, **kw}


def cards(*ids):
    """Word cards in a row, laid out like the original lessons do."""
    n = len(ids)
    return [{"id": i, "x": (k + 0.5) / n, "sz": 0.58} for k, i in enumerate(ids)]


LESSONS = [
# 1 ------------------------------------------------------------------ Szia, maci!
# Goal: the bell rings – maci has come to visit. Welcome him, play with him, and see him off with a letter.
{"id": "ch7_koszones", "beats": [
    {"t": "tap", "place": "gate", "cast": [{"id": "emma", "x": 0.25}], "props": [{"id": "csengo", "x": 0.7, "y": 0.5, "s": 0.26}],
     "lines": ["st7_valaki_csenget"], "prompt": "st7_nyisd_ki", "target": "csengo", "reply": ["st7_itt_a_maci"]},
    {"t": "find", "place": "gate", "props": [], "cast": cards("jo_estet", "jo_reggelt_x", "jo_ejszakat"),
     "prompt": "st7_reggel_mit_mondunk", "answer": "jo_reggelt_x", "among": ["jo_estet", "jo_ejszakat"], "reply": ["st7_jo_reggelt"]},
    rep("Jó reggelt, maci!", cast=[{"id": "emma", "x": 0.3}, {"id": "maci", "x": 0.7, "act": "wave"}]),
    {"t": "say", "lines": [Mc("st7_szia_emma"), E("Szia, maci! Gyere be!")]},
    rep("Szia, maci!"),
    ask(Mc("Hogy vagy, Emma?"), "Jól vagyok.", place="hall", cast=[{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "maci", "x": 0.7}]),
    ask(Mc("Sokat nőttél! Hány éves vagy?"), "Három éves vagyok."),
    {"t": "seek", "place": "hall", "cast": [], "props": [], "lines": [Mc("Játsszunk bújócskát!"), "A cica elbújt. Hol van a cica?"],
     "spots": [{"e": "🛋️", "x": 0.22, "y": 0.7, "s": 0.3}, {"e": "🪴", "x": 0.78, "y": 0.68, "s": 0.26, "hide": "cica"},
               {"e": "🧺", "x": 0.5, "y": 0.74, "s": 0.24}], "order": ["cica"], "say": {"cica": "st_miau"}},
    ask("Hol volt a cica?", "A virág mögött.", cast=[{"id": "emma", "x": 0.2, "act": "happy"}, {"id": "maci", "x": 0.5, "act": "happy"}, {"id": "cica", "x": 0.8}]),
    {"t": "step", "lines": [E("Megvagy, cica!"), "A maci tapsol. Írjuk fel a táblára, kivel játszunk: maci!"], "step": {"t": "trace", "word": "maci"}},
    {"t": "say", "place": "gate", "cast": [{"id": "emma", "x": 0.3}, {"id": "maci", "x": 0.7}], "props": [{"id": "level", "x": 0.5, "y": 0.3, "s": 0.22}],
     "lines": ["st7_maci_hazamegy", E("Várj, maci! Írok neked egy levelet.")]},
    {"t": "step", "lines": ["Emma aláírja a levelet. Rakd ki: Emma!"], "step": {"t": "spell", "words": ["emma"], "n": 1}},
    {"t": "drag", "props": [], "lines": ["Kész a levél."], "prompt": "Add oda a macinak!", "items": ["level"], "answer": "level", "to": "maci",
     "then": {"cast": {"maci": {"act": "happy"}}}, "reply": [Mc("Köszönöm szépen, Emma!")]},
    {"t": "say", "lines": ["A maci indul haza.", Mc("Viszontlátásra, Emma! Jó estét!")]},
    {"t": "meet", "place": "gate", "props": [], "cast": [{"id": "emma", "x": 0.3}, {"id": "maci", "x": 0.7}],
     "lines": [E("st7_viszlat_maci")], "prompt": "st7_integess", "who": ["maci"], "act": "wave"},
    rep("st7_viszlat_maci"),
    {"t": "reward", "lines": ["st7_kaptal_lila_masni"]},
]},

# 2 ------------------------------------------------------------------ Kérem szépen, köszönöm
# Goal: a tea party in the garden – every guest asks nicely and gets served, and the spilled tea is put right.
{"id": "ch7_udvarias", "beats": [
    {"t": "say", "place": "garden", "props": [], "cast": [{"id": "emma", "x": 0.2}, {"id": "maci", "x": 0.5}, {"id": "cica", "x": 0.8}],
     "lines": ["st7_teadelutan", E("Kiírom a táblára, mit iszunk!")]},
    {"t": "step", "lines": ["Írd fel a táblára: tea!"], "step": {"t": "trace", "word": "tea"}},
    {"t": "say", "lines": [Mc("st7_maci_ker_sutit"), "A maci szépen kér. Azt mondja: kérem szépen!"]},
    rep("w_kerem_szepen"),
    {"t": "drag", "cast": [{"id": "emma", "x": 0.2}, {"id": "maci", "x": 0.75}], "lines": ["Mit kért a maci?"], "prompt": "st_vidd_oda",
     "items": ["keksz", "tej", "alma"], "answer": "keksz", "to": "maci", "then": {"cast": {"maci": {"act": "eat"}}}, "reply": [Mc("Köszönöm szépen!")]},
    ask("Mit mondott a maci?", "Köszönöm szépen!"),
    {"t": "count", "cast": [{"id": "emma", "x": 0.2}, {"id": "cica", "x": 0.75}], "lines": [C("Én két kekszet kérek szépen!")], "prompt": "st_tedd_tanyerra",
     "item": "keksz", "to": "cica", "n": 2, "then": {"cast": {"cica": {"act": "eat"}}}, "reply": [C("Köszönöm, Emma!")]},
    ask("Hány kekszet kért a cica?", "Két kekszet kért."),
    {"t": "find", "cast": cards("nem_x", "igen_x"), "lines": ["Emma megkínálja a macit."], "prompt": "st7_kersz_meg",
     "answer": "igen_x", "among": ["nem_x"], "reply": ["st7_igen_kerek"]},
    rep("st7_igen_kerek", cast=[{"id": "emma", "x": 0.2}, {"id": "maci", "x": 0.5, "act": "drink"}, {"id": "cica", "x": 0.8}]),
    {"t": "say", "cast": [{"id": "emma", "x": 0.2}, {"id": "maci", "x": 0.5}, {"id": "cica", "x": 0.8, "act": "surprised"}], "lines": ["st7_cica_tusszog"]},
    {"t": "find", "cast": cards("egeszsegedre", "bocsanat", "sok_szerencset"), "prompt": "st7_mit_mondunk_tusszent",
     "answer": "egeszsegedre", "among": ["bocsanat", "sok_szerencset"], "reply": ["st7_egeszsegedre"]},
    {"t": "say", "cast": [{"id": "cica", "x": 0.4, "act": "run"}, {"id": "maci", "x": 0.75, "act": "sad"}], "lines": ["st7_cica_felboritja"]},
    {"t": "find", "cast": cards("bocsanat", "koszonom_x", "szia"), "prompt": "st7_mit_mond_cica",
     "answer": "bocsanat", "among": ["koszonom_x", "szia"], "reply": ["st7_bocsanat_maci"]},
    rep("st7_bocsanat_maci", cast=[{"id": "emma", "x": 0.2}, {"id": "maci", "x": 0.5}, {"id": "cica", "x": 0.8, "act": "sad"}]),
    {"t": "say", "lines": [Mc("Semmi baj, cica!"), E("Töltök új teát a macinak.")]},
    {"t": "step", "lines": ["Ez a maci csészéje. Emma ráírja a nevét. Rakd ki: maci!"], "step": {"t": "spell", "words": ["maci"], "n": 1}},
    {"t": "say", "cast": [{"id": "emma", "x": 0.2, "act": "happy"}, {"id": "maci", "x": 0.5, "act": "drink"}, {"id": "cica", "x": 0.8, "act": "happy"}],
     "lines": [Mc("Köszönöm a teát! Nagyon finom.")]},
    {"t": "reward", "lines": ["st7_kaptal_sziv_nyaklanc"]},
]},

# 3 ------------------------------------------------------------------ Vidám vagy szomorú?
# Goal: everybody is cheerful except papa, whose picture tore – mend it so that everyone is cheerful again.
{"id": "ch7_erzesek", "beats": [
    {"t": "say", "place": "hall", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "cica", "x": 0.7, "act": "happy"}],
     "lines": ["Emma ma vidám. A cica is vidám."]},
    ask(C("Hogy vagy, Emma?"), "Vidám vagyok."),
    {"t": "step", "lines": [E("Lerajzolom a vidám arcomat!"), "Emma aláírja: vidám."], "step": {"t": "letter", "l": "v", "word": "vidam"}},
    {"t": "step", "lines": ["Most írd alá az egész szót: vidám!"], "step": {"t": "trace", "word": "vidam"}},
    {"t": "find", "cast": [{"id": "emma", "x": 0.2, "act": "happy"}, {"id": "papa", "x": 0.5, "act": "sad"}, {"id": "cica", "x": 0.8, "act": "happy"}],
     "lines": ["Bejön papa."], "prompt": "st7_ki_szomoru", "answer": "papa", "among": ["emma", "cica"], "reply": ["st7_papa_szomoru"]},
    rep("st7_papa_szomoru"),
    {"t": "tap", "cast": [{"id": "emma", "x": 0.25}, {"id": "papa", "x": 0.7, "act": "sad"}], "lines": ["Kérdezzük meg, mi a baj!"],
     "prompt": "st_erintsd_papat", "target": "papa",
     "reply": [E("Mi a baj, papa?"), P("Elszakadt a kedvenc képem."), E("Ne sírj, papa! Összerakjuk.")]},
    {"t": "puzzle", "pic": "pz_ch7_erzesek", "name": None},
    {"t": "step", "lines": [P("Kész a kép! Emma és a cica van rajta."), "Emma ráírja a képre, kié. Rakd ki: papa!"],
     "step": {"t": "spell", "words": ["papa"], "n": 1}},
    {"t": "pet", "cast": [{"id": "emma", "x": 0.2}, {"id": "papa", "x": 0.55, "act": "sad"}], "lines": [P("Köszönöm, Emma!")],
     "prompt": "st7_oleld_papat", "who": "papa", "times": 1, "then": {"cast": {"papa": {"act": "happy"}}}, "reply": ["st7_papa_mar_vidam"]},
    ask("Hogy van most papa?", "Papa már vidám."),
    {"t": "say", "cast": [{"id": "emma", "x": 0.2, "act": "surprised"}, {"id": "kutya", "x": 0.5, "act": "angry"}, {"id": "cica", "x": 0.8, "act": "scared"}],
     "lines": ["Hirtelen beszalad a kutya. Hangosan ugat!"]},
    {"t": "find", "prompt": "st7_ki_ijedt", "answer": "cica", "among": ["emma", "kutya"], "reply": ["st7_cica_ijedt"]},
    rep("st7_cica_ijedt"),
    {"t": "find", "prompt": "st7_ki_merges", "answer": "kutya", "among": ["emma", "cica"], "reply": ["st7_kutya_merges", K("Én is látni akarom a képet!")]},
    {"t": "say", "cast": [{"id": "papa", "x": 0.2, "act": "happy"}, {"id": "kutya", "x": 0.5, "act": "happy"}, {"id": "cica", "x": 0.8, "act": "happy"}],
     "lines": ["Papa megmutatja a képet a kutyának.", "A kutya már nem mérges. A cica már nem fél."]},
    ask("Ki volt mérges?", "A kutya volt mérges."),
    {"t": "say", "cast": [{"id": "emma", "x": 0.2, "act": "happy"}, {"id": "papa", "x": 0.5, "act": "happy"}, {"id": "mama", "x": 0.8, "act": "happy"}],
     "lines": [M("Büszke vagyok rád, Emma!"), "st7_szerelmes", "Most mindenki vidám!"]},
    rep("Mindenki vidám!"),
    {"t": "reward", "lines": ["st7_kaptal_zold_ruha"]},
]},

# 4 ------------------------------------------------------------------ Mi a baj?
# Goal: the cat is crying – find out what is wrong each time and help, until nobody has a problem.
{"id": "ch7_mi_a_baj", "beats": [
    {"t": "tap", "place": "kitchen", "props": [], "cast": [{"id": "emma", "x": 0.25}, {"id": "cica", "x": 0.72, "act": "sad"}],
     "lines": ["st7_cica_nyavog"], "prompt": "st_erintsd_cicat", "target": "cica", "reply": [C("st7_ehes_vagyok_cica")]},
    ask("Mi a baj? Mit mondott a cica?", "Éhes vagyok."),
    {"t": "drag", "lines": ["A cica éhes."], "prompt": "st7_mit_adjunk", "items": ["tej", "keksz", "parna"], "answer": "keksz", "to": "cica",
     "then": {"cast": {"cica": {"act": "eat"}}}, "reply": ["st7_cica_jollakott"]},
    rep("st7_cica_jollakott"),
    {"t": "step", "lines": [E("Csinálok neked egy táblát, cica!"), "Ha a cica éhes, megmutatja. Most írd le: éhes!"], "step": {"t": "trace", "word": "ehes"}},
    {"t": "drag", "cast": [{"id": "emma", "x": 0.25}, {"id": "cica", "x": 0.72, "act": "sad"}], "lines": [C("st7_szomjas_vagyok_cica")], "prompt": "st7_mit_adjunk",
     "items": ["parna", "tej", "keksz"], "answer": "tej", "to": "cica", "then": {"cast": {"cica": {"act": "drink"}}}, "reply": ["st7_mar_nem_szomjas"]},
    ask("Mit ivott a cica?", "A cica tejet ivott."),
    {"t": "step", "lines": ["Elfogyott a tej. Emma felírja a listára. Rakd ki: tej!"], "step": {"t": "spell", "words": ["tej"], "n": 1}},
    {"t": "pet", "cast": [{"id": "emma", "x": 0.25}, {"id": "cica", "x": 0.72, "act": "sad"}], "lines": [C("Miau! Most meg álmos vagyok!")], "prompt": "st_simogasd",
     "who": "cica", "times": 3, "then": {"cast": {"cica": {"act": "sleep"}}}, "reply": ["A cica elaludt."]},
    rep("Pszt! A cica alszik."),
    {"t": "say", "cast": [{"id": "emma", "x": 0.25}, {"id": "maci", "x": 0.7, "act": "sad"}], "lines": ["Bejön a maci. Neki is van valami baja."]},
    {"t": "find", "cast": cards("pisilni_kell", "segits_kerlek", "rosszul_erzi_magat"), "prompt": "st7_maci_ugral",
     "answer": "pisilni_kell", "among": ["segits_kerlek", "rosszul_erzi_magat"], "reply": ["st7_gyorsan_vece"]},
    {"t": "say", "cast": [{"id": "emma", "x": 0.25}, {"id": "maci", "x": 0.7, "act": "sad"}], "lines": ["A maci visszajött. Most ő is éhes.", "A keksz fent van a polcon."]},
    {"t": "find", "cast": cards("melegem_van", "segits_kerlek", "olelj_meg"), "prompt": "st7_nem_eri_el",
     "answer": "segits_kerlek", "among": ["melegem_van", "olelj_meg"], "reply": [E("st7_segitek")]},
    rep("st7_segitek", cast=[{"id": "emma", "x": 0.25, "act": "happy"}, {"id": "maci", "x": 0.7, "act": "eat"}]),
    ask("Mit kért a maci?", "Segíts, kérlek!"),
    {"t": "step", "lines": [Mc("Köszönöm szépen, Emma!"), "Emma ráírja a dobozra, mi van benne. Írd le: keksz!"], "step": {"t": "trace", "word": "keksz"}},
    {"t": "say", "cast": [{"id": "emma", "x": 0.25, "act": "happy"}, {"id": "maci", "x": 0.7, "act": "happy"}], "lines": ["Most már senkinek nincs baja."]},
    {"t": "reward", "lines": ["st7_kaptal_sarga_masni"]},
]},

# 5 ------------------------------------------------------------------ Kész az étel!
# Goal: tonight is the New Year party, but first lunch – cook the soup, eat together, then take the bored cat to the party.
{"id": "ch7_kesz_az_etel", "beats": [
    {"t": "say", "place": "kitchen", "cast": [{"id": "emma", "x": 0.25}, {"id": "mama", "x": 0.75}], "props": [{"id": "so", "x": 0.5, "y": 0.4, "s": 0.3}],
     "lines": [M("Este újévi buli lesz. De előbb ebédelünk!"), M("Levest főzök. Kell bele egy kis só!"), "A polcon sok üveg van. Emma ráírja az egyikre: só."]},
    {"t": "step", "lines": ["Így mama mindig megtalálja a sót."], "step": {"t": "letter", "l": "s", "word": "so"}},
    {"t": "say", "place": "dining", "props": [], "cast": [{"id": "emma", "x": 0.2}, {"id": "papa", "x": 0.5, "act": "wave"}, {"id": "mama", "x": 0.8}],
     "lines": ["Nyílik az ajtó.", P("st7_itthon_vagyok")]},
    rep("w_itthon_vagyok"),
    {"t": "say", "lines": [M("st7_kesz_az_etel"), P("Mi az ebéd?"), M("Kiírjuk a táblára!")]},
    {"t": "step", "lines": ["Rakd ki, mi az ebéd: leves!"], "step": {"t": "spell", "words": ["leves"], "n": 1}},
    {"t": "say", "cast": [{"id": "emma", "x": 0.2, "act": "eat"}, {"id": "papa", "x": 0.5, "act": "eat"}, {"id": "mama", "x": 0.8, "act": "drink"}],
     "lines": [M("Jó étvágyat!")]},
    rep("Jó étvágyat!"),
    ask(M("Milyen a leves?"), "Nagyon finom!"),
    {"t": "copy", "lines": [C("Miau! Én is éhes vagyok!")], "prompt": "st_vidd_cicat", "who": "cica",
     "copies": {"emma": "st_cica_eszik", "papa": "st_cica_eszik", "mama": "st_cica_iszik"}, "n": 2},
    ask("Mit evett papa?", "Papa levest evett."),
    {"t": "say", "cast": [{"id": "emma", "x": 0.25}, {"id": "cica", "x": 0.7, "act": "sad"}],
     "lines": ["Vége az ebédnek.", C("st7_unalmas"), E("Ne búsulj, cica! Este buli lesz.")]},
    {"t": "step", "lines": ["Emma meghívót ír a cicának. Most írd le: cica!"], "step": {"t": "trace", "word": "cica"}},
    {"t": "meet", "place": "ballroom_c", "props": [], "cast": [{"id": "emma", "x": 0.2}, {"id": "papa", "x": 0.45}, {"id": "mama", "x": 0.7}, {"id": "cica", "x": 0.9, "sz": 0.8}],
     "lines": ["Este a cica viszi a meghívót a bálterembe.", "st7_ujevi_buli", E("Gyertek táncolni!")], "prompt": "Hívd táncolni őket!", "who": ["papa", "mama", "cica"], "act": "dance"},
    {"t": "say", "lines": [P("st7_boldog_uj_evet")]},
    rep("st7_boldog_uj_evet"),
    {"t": "reward", "lines": ["st7_kaptal_narancs_ruha"]},
]},

# 6 ------------------------------------------------------------------ A bátor cica
# Goal: the dog chases the frightened cat – make the cat brave and the two of them friends.
{"id": "ch7_bator", "beats": [
    {"t": "say", "place": "garden", "props": [], "cast": [{"id": "emma", "x": 0.15}, {"id": "cica", "x": 0.45, "act": "scared"}, {"id": "kutya", "x": 0.8, "act": "run"}],
     "lines": ["st7_kutya_kergeti"]},
    {"t": "find", "cast": cards("vigyazz", "szia_x", "igen"), "prompt": "st7_mit_kialtunk",
     "answer": "vigyazz", "among": ["szia_x", "igen"], "reply": ["st7_vigyazz_cica"]},
    rep("st7_vigyazz_cica", cast=[{"id": "emma", "x": 0.3}]),
    {"t": "seek", "place": "garden", "cast": [], "props": [], "lines": ["A cica elszaladt és elbújt. Hol van a cica?"],
     "spots": [{"pic": "fa", "x": 0.2, "y": 0.6, "s": 0.32}, {"pic": "bokor", "x": 0.56, "y": 0.7, "s": 0.3, "hide": "cica"},
               {"pic": "ko", "x": 0.85, "y": 0.8, "s": 0.22}], "order": ["cica"], "say": {"cica": "st_miau"}},
    ask("Hol volt a cica?", "A bokor mögött.", cast=[{"id": "emma", "x": 0.25}, {"id": "cica", "x": 0.65, "act": "scared"}]),
    {"t": "pet", "lines": ["st7_cica_felenk"], "prompt": "st_simogasd", "who": "cica", "times": 3,
     "then": {"cast": {"cica": {"act": "happy"}}}, "reply": ["st7_cica_bator"]},
    rep("st7_cica_bator"),
    {"t": "step", "lines": [E("Kapsz egy érmet, cica!"), "Emma ráírja az éremre: bátor. Írd le!"], "step": {"t": "trace", "word": "bator"}},
    ask(E("Milyen vagy most, cica?"), "Bátor vagyok."),
    {"t": "say", "cast": [{"id": "emma", "x": 0.15}, {"id": "cica", "x": 0.45, "act": "happy"}, {"id": "kutya", "x": 0.8, "act": "sad"}],
     "lines": ["A bátor cica odamegy a kutyához.", K("Bocsánat, cica! Csak játszani akartam."), C("Semmi baj. Játsszunk együtt!")]},
    {"t": "drag", "lines": ["A kutya játszani akar."], "prompt": "Adj neki játékot!", "items": ["parna", "labda", "keksz"], "answer": "labda", "to": "kutya",
     "then": {"cast": {"kutya": {"act": "run"}, "cica": {"act": "run"}}}, "reply": ["st7_mar_baratok"]},
    ask("Kik a barátok?", "A cica és a kutya."),
    {"t": "step", "lines": ["Emma táblát ír a kertbe: itt barátok játszanak. Rakd ki a nevüket!"], "step": {"t": "spell", "words": ["cica", "kutya"], "n": 2}},
    {"t": "say", "cast": [{"id": "emma", "x": 0.15, "act": "happy"}, {"id": "cica", "x": 0.45, "act": "happy"}, {"id": "kutya", "x": 0.8, "act": "happy"}],
     "lines": ["A cica már nem fél a kutyától.", "st7_elnevetik"]},
    rep("st7_elnevetik"),
    {"t": "reward", "lines": ["st7_kaptal_kek_ruha"]},
]},

# 7 ------------------------------------------------------------------ Szeretlek!
# Goal: it is bedtime – finish the diary, say good night to mama and get the cat (and Emma) to sleep.
{"id": "ch7_szeretlek", "beats": [
    {"t": "say", "place": "bedroom", "night": False, "props": [], "cast": [{"id": "emma", "x": 0.3}, {"id": "mama", "x": 0.7}],
     "lines": ["Este van.", "st7_mama_kefeli"]},
    ask(M("Hogy vagy, Emma?"), "Álmos vagyok."),
    {"t": "find", "cast": [{"id": "maci", "x": 0.2}, {"id": "cica", "x": 0.5}, {"id": "emma", "x": 0.8}],
     "lines": ["Emma még ír a naplójába. Mi történt ma?"], "prompt": "st7_ki_felt", "answer": "cica", "among": ["maci", "emma"], "reply": ["st7_cica_felt_kutyatol"]},
    {"t": "step", "lines": ["Írd be a naplóba, ki félt: cica!"], "step": {"t": "trace", "word": "cica"}},
    ask(M("És most milyen a cica?"), "A cica bátor.", cast=[{"id": "emma", "x": 0.3}, {"id": "mama", "x": 0.7}]),
    {"t": "step", "lines": ["Emma szívet rajzol mamának a naplóba. Rakd ki: szív!"], "step": {"t": "spell", "words": ["sziv"], "n": 1}},
    {"t": "pet", "lines": [E("st7_olelj_meg")], "prompt": "st7_oleld_mamat", "who": "mama", "times": 1,
     "then": {"cast": {"mama": {"act": "happy"}}}, "reply": [M("st7_szeretlek")]},
    rep("Szeretlek, mama!"),
    {"t": "find", "cast": cards("jo_ejszakat_x", "jo_reggelt_x", "jo_napot"), "lines": ["Ideje lefeküdni."], "prompt": "st7_este_mit",
     "answer": "jo_ejszakat_x", "among": ["jo_reggelt_x", "jo_napot"], "reply": ["st7_jo_ejt"]},
    rep("st7_jo_ejt", cast=[{"id": "emma", "x": 0.3}, {"id": "mama", "x": 0.7, "act": "happy"}]),
    {"t": "say", "cast": [{"id": "emma", "x": 0.3}, {"id": "cica", "x": 0.65, "act": "sad"}], "lines": [C("Miau! Én nem tudok elaludni.")]},
    {"t": "pet", "lines": [E("st7_puszi")], "prompt": "st7_adj_puszit", "who": "cica", "times": 1,
     "then": {"cast": {"cica": {"act": "sleep"}}}, "reply": [E("st7_aludj_jol")]},
    rep("st7_aludj_jol"),
    ask("Ki alszik már?", "A cica alszik."),
    {"t": "tap", "place": "bedroom", "night": False, "cast": [{"id": "emma", "x": 0.3}, {"id": "cica", "x": 0.62, "act": "sleep"}],
     "props": [{"id": "lamp", "x": 0.86, "y": 0.42, "s": 0.2}], "lines": ["Emma is álmos."], "prompt": "st_kapcsold", "target": "lamp",
     "then": {"night": True, "cast": {"emma": {"act": "sleep"}}}, "reply": ["st_jo_ejt_mind"]},
    {"t": "reward", "lines": ["st7_kaptal_sziv_ruha"]},
]},
]
