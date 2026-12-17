# Chapter 14 – "A sárkány és a hercegnő", rewritten as connected stories (see README.md).

E = lambda t: {"k": t, "who": "emma"}
P = lambda t: {"k": t, "who": "papa"}
M = lambda t: {"k": t, "who": "mama"}
C = lambda t: {"k": t, "who": "cica"}
S = lambda t: {"k": t, "who": "sarkany"}
KF = lambda t: {"k": t, "who": "kiralyfi"}
T = lambda t: {"k": t, "who": "tunder"}


def rep(text, **kw):
    return {"t": "repeat", "lines": ["mondd", text], "clip": text, **kw}


def ask(q, a, **kw):
    return {"t": "ask", "lines": [q], "clip": a, **kw}


def three(a, b, c):
    return [{"id": a, "x": 1 / 6, "sz": 0.56}, {"id": b, "x": 0.5, "sz": 0.56}, {"id": c, "x": 5 / 6, "sz": 0.56}]


LESSONS = [
# 1 ------------------------------------------------------------------ A királyi zenekar: hol a vonó?
# Goal: tonight is the ball and the orchestra must be ready; the cat runs off with the violin bow, Emma gets it
# back, and the cat gets the free harp so everyone can play.
{"id": "ch14_zenekar", "beats": [
    {"t": "say", "place": "throne", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "papa", "x": 0.72}],
     "lines": [{"k": "st14_bal_lesz", "who": "papa"}, P("Írjuk ki a bálterem ajtajára!")]},
    {"t": "step", "lines": ["Írd ki az ajtóra: bál!"], "step": {"t": "trace", "word": "bal"}},
    rep("Ma este bál lesz!"),
    {"t": "say", "place": "ballroom", "props": [], "cast": three("hegedu", "zongora", "gitar"),
     "lines": ["st14_zenekar_gyakorol", "Szól a hegedű, a zongora és a gitár.", "A hárfán még senki sem játszik."]},
    {"t": "say", "place": "ballroom", "props": [], "cast": [{"id": "hegedu", "x": 0.3, "sz": 0.56}, {"id": "cica", "x": 0.75, "act": "run"}],
     "lines": ["st14_hegedus", "Jaj! A cica elkapta a vonót, és elszaladt!"]},
    ask("Mit vitt el a cica?", "A cica elvitte a vonót."),
    {"t": "seek", "place": "ballroom", "cast": [], "props": [], "lines": ["A cica elbújt a vonóval. Hol van a cica?"],
     "spots": [{"pic": "kanape", "x": 0.22, "y": 0.7, "s": 0.3}, {"pic": "fuggony", "x": 0.58, "y": 0.55, "s": 0.32, "hide": "cica", "line": "A cica a függöny mögött volt!"},
               {"pic": "fotel", "x": 0.85, "y": 0.72, "s": 0.26}], "order": ["cica"]},
    {"t": "tap", "place": "ballroom", "cast": [{"id": "emma", "x": 0.22}, {"id": "cica", "x": 0.85, "sz": 0.6, "act": "surprised"}],
     "props": [{"id": "vono", "x": 0.55, "y": 0.62, "s": 0.26}],
     "lines": ["st14_cica_elejtette"], "prompt": "st14_add_vissza", "target": "vono", "reply": ["st14_koszi_vono"]},
    rep("A hegedűs hegedül."),
    ask("Mivel hegedül a hegedűs?", "A hegedűs vonóval hegedül."),
    {"t": "say", "place": "ballroom", "props": [], "cast": [{"id": "emma", "x": 0.3}, {"id": "cica", "x": 0.7, "act": "sad"}],
     "lines": [C("Bocsánat! Én is zenélni akarok!"), E("Semmi baj, cica! Kapsz egy kottát.")]},
    {"t": "step", "lines": ["Mi áll a cica kottáján? Rakd ki: zene!"], "step": {"t": "spell", "words": ["zene"], "n": 1}},
    {"t": "find", "place": "ballroom", "props": [], "cast": three("gitar", "zongora", "harfa"),
     "lines": ["Van még egy szabad hangszer. Nagyon sok húrja van."],
     "prompt": "st14_melyik_sok_hur", "answer": "harfa", "among": ["gitar", "zongora"], "reply": ["st14_harfa_angyal", "A cica pengeti a hárfát."]},
    {"t": "say", "place": "ballroom", "props": [], "cast": [{"id": "emma", "x": 0.2, "act": "happy"}, {"id": "cica", "x": 0.5, "act": "happy"}, {"id": "papa", "x": 0.8, "act": "happy"}],
     "lines": ["Szól a zene. A cica is énekel: miau, miau!", P("Kész a zenekar! Kezdődhet a bál.")]},
    rep("Szól a zene!"),
    {"t": "reward", "lines": ["st14_kaptal_hangjegy"]},
]},

# 2 ------------------------------------------------------------------ Trombita és dob: papa nem hallja a zenét
# Goal: papa cannot hear the music; Emma gets the loud instruments out so he hears it and joins in, then finds a
# quiet one for the cat so everybody can play together.
{"id": "ch14_dob", "beats": [
    {"t": "say", "place": "ballroom", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "dance"}, {"id": "papa", "x": 0.72}],
     "lines": [P("Ez a zene túl halk! Nem hallom."), "st14_hangosabb"]},
    {"t": "say", "lines": ["A hangszerek a ládában vannak.", "De jaj! Összekeveredtek a játék autókkal. Válogasd szét!"]},
    {"t": "sort", "bins": [{"world": "zene", "icon": "dob", "items": ["trombita", "dob", "furulya"]}, {"world": "jarmu", "icon": "auto", "items": ["bicikli", "mentoauto", "auto"]}]},
    {"t": "say", "place": "ballroom", "props": [], "cast": three("trombita", "dob", "cintanyer"),
     "lines": ["A ládában trombita, dob és cintányér volt.", "st14_hangos_hangszerek"]},
    {"t": "step", "lines": ["Az egyik Emmáé lesz. Írd rá a nevét: dob!"], "step": {"t": "trace", "word": "dob"}},
    {"t": "find", "place": "ballroom", "props": [], "cast": three("dob", "furulya", "trombita"),
     "prompt": "st14_mi_szol_bumm", "answer": "dob", "among": ["furulya", "trombita"], "reply": ["st14_dob_bumm"]},
    {"t": "pet", "place": "ballroom", "props": [], "cast": [{"id": "dob", "x": 0.5, "sz": 0.6}], "lines": [],
     "prompt": "st14_dobolj", "who": "dob", "times": 3, "reply": ["Bumm, bumm, bumm! Emma dobol."]},
    rep("A dob hangos!"),
    {"t": "say", "place": "ballroom", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "papa", "x": 0.72, "act": "happy"}],
     "lines": [P("Ezt már hallom! Én is játszom. Hol a trombitám?")]},
    {"t": "find", "place": "ballroom", "props": [], "cast": three("furulya", "trombita", "sip"),
     "prompt": "Melyik papa trombitája?", "answer": "trombita", "among": ["furulya", "sip"], "reply": ["Ez az! Papa trombitál: tá-tá-tá!"]},
    ask("Min játszik papa?", "Papa trombitán játszik."),
    rep("Szól a trombita!"),
    {"t": "find", "place": "ballroom", "props": [], "cast": three("cintanyer", "sip", "fuvola"),
     "lines": ["Mama is beáll a zenekarba."], "prompt": "st14_mi_szol_csing", "answer": "cintanyer", "among": ["sip", "fuvola"], "reply": ["st14_cintanyer_csing"]},
    {"t": "say", "place": "ballroom", "props": [], "cast": [{"id": "emma", "x": 0.3}, {"id": "cica", "x": 0.7, "act": "scared"}],
     "lines": [C("Jaj, ez nagyon hangos! Én a halk zenét szeretem.")]},
    {"t": "say", "place": "ballroom", "props": [], "cast": three("furulya", "fuvola", "sip"),
     "lines": ["Emma halk hangszert keres a cicának.", "Itt a furulya, a fuvola és a síp.", "st14_halk_hangszerek"]},
    {"t": "step", "lines": ["A cica a sípot kéri. Rakd ki a nevét: síp!"], "step": {"t": "spell", "words": ["sip"], "n": 1}},
    ask("Melyik hangos: a dob vagy a síp?", "A dob hangos."),
    {"t": "say", "place": "ballroom_c", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "dance"}, {"id": "papa", "x": 0.7, "act": "dance"}],
     "lines": ["Most mindenki együtt játszik.", "st14_tancolunk"]},
    rep("st14_tancolunk"),
    {"t": "reward", "lines": ["st14_kaptal_csako"]},
]},

# 3 ------------------------------------------------------------------ Jön a sárkány: elvitte a koronát
# Goal: the dragon stole the princess's crown; Emma and the prince follow it to its cave and find out who has it.
{"id": "ch14_sarkany", "beats": [
    {"t": "say", "place": "ballroom_c", "props": [{"id": "korona", "x": 0.5, "y": 0.45, "s": 0.24}], "cast": [{"id": "emma", "x": 0.2, "act": "happy"}],
     "lines": ["st14_a_korona_ragyog"]},
    {"t": "say", "place": "ballroom_c", "props": [], "cast": [{"id": "sarkany", "x": 0.55, "sz": 0.8}, {"id": "emma", "x": 0.15, "act": "scared"}],
     "lines": ["st14_jon_a_sarkany", "st14_elvitte_koronat"]},
    ask("Ki jön ide?", "Jön a sárkány!"),
    {"t": "say", "place": "throne", "props": [], "cast": [{"id": "kiralylany", "x": 0.35, "sz": 0.6}, {"id": "emma", "x": 0.75, "act": "sad"}],
     "lines": ["A korona a királylányé volt.", "st14_kiralylany_sir"]},
    rep("A királylány sír."),
    {"t": "step", "lines": [E("Ne sírj, királylány! Kiírjuk, hogy keressük a koronádat.")], "step": {"t": "letter", "l": "ly", "word": "kiralylany"}},
    {"t": "step", "lines": ["És mit keresünk? Írd le: korona!"], "step": {"t": "trace", "word": "korona"}},
    {"t": "say", "place": "throne", "props": [], "cast": [{"id": "kiralyfi", "x": 0.35, "sz": 0.62}, {"id": "emma", "x": 0.75, "act": "happy"}],
     "lines": ["A királyfi elolvassa.", {"k": "st14_kiralyfi_segit", "who": "kiralyfi"}, "st14_bator_emma"]},
    rep("st14_kiralyfi_segit"),
    {"t": "say", "lines": [KF("Van egy képem a koronáról."), KF("Jaj, elszakadt! Rakd össze, hogy megismerjük!")]},
    {"t": "puzzle", "pic": "pz_ch14_sarkany", "name": "korona"},
    {"t": "pet", "place": "gate", "props": [], "cast": [{"id": "hinto", "x": 0.25, "sz": 0.56}, {"id": "unikornis", "x": 0.72, "sz": 0.56}],
     "lines": ["Messze van a sárkány. De a kapuban vár a hintó."], "prompt": "Simogasd meg az unikornist, hogy elinduljon!", "who": "unikornis", "times": 2,
     "reply": ["Az unikornis húzza a hintót. Gyerünk!"]},
    ask("Mivel megy Emma a sárkány után?", "Emma hintóval megy."),
    {"t": "say", "place": "cave", "props": [], "cast": [{"id": "emma", "x": 0.25, "act": "scared"}, {"id": "faklya", "x": 0.7, "sz": 0.5}],
     "lines": ["st14_barlang"]},
    {"t": "step", "lines": ["Hogy visszataláljunk, írd a falra: fáklya!"], "step": {"t": "trace", "word": "faklya"}},
    {"t": "say", "place": "cave", "props": [], "cast": [{"id": "hetfeju_sarkany", "x": 0.55, "sz": 0.8}, {"id": "emma", "x": 0.15, "act": "scared"}],
     "lines": ["Bent valaki morog.", "st14_het_feje"]},
    {"t": "find", "place": "cave", "props": [], "cast": three("sarkany", "hetfeju_sarkany", "unikornis"),
     "lines": ["A királyfi nem látja a sötétben. Mutasd meg neki!"], "prompt": "st14_kinek_het_feje", "answer": "hetfeju_sarkany", "among": ["sarkany", "unikornis"], "reply": ["st14_het_fej_szamold"]},
    ask("Hány feje van a sárkánynak?", "Hét feje van."),
    {"t": "say", "place": "cave", "props": [], "cast": [{"id": "hetfeju_sarkany", "x": 0.6, "sz": 0.8}, {"id": "emma", "x": 0.15, "act": "scared"}],
     "lines": ["st14_morog", E("Nála van a korona! De én nem félek.")]},
    rep("st14_morog"),
    {"t": "reward", "lines": ["st14_kaptal_kopeny"]},
]},

# 4 ------------------------------------------------------------------ Altatódal a sárkánynak
# Goal: get the crown back from the big dragon; Emma calls for help, lulls it to sleep with the flute, takes the
# crown, and invites the lonely dragon to the ball.
{"id": "ch14_altato", "beats": [
    {"t": "say", "place": "cave", "props": [], "cast": [{"id": "emma", "x": 0.3}, {"id": "kiralyfi", "x": 0.7, "sz": 0.6}],
     "lines": ["A sárkány nem adja vissza a koronát.", "st14_mit_csinaljunk", E("Hívjunk segítséget!")]},
    rep("Segítség!"),
    {"t": "say", "place": "cave", "props": [], "cast": three("tunder", "varazslo", "dzsinn"),
     "lines": ["st14_segitok_jonnek", "Itt a tündér, a varázsló és a dzsinn."]},
    {"t": "say", "place": "cave", "props": [], "cast": [{"id": "tunder", "x": 0.5, "sz": 0.6}], "lines": [{"k": "st14_tunder_tanacs", "who": "tunder"}]},
    ask("Milyen a sárkány?", "A sárkány fáradt."),
    {"t": "drag", "place": "cave", "props": [], "cast": [{"id": "emma", "x": 0.75}], "lines": [],
     "prompt": "st14_mivel_altassuk", "items": ["furulya", "agyu", "lanc"], "answer": "furulya", "to": "emma", "reply": ["st14_altatodal_szol"]},
    {"t": "step", "lines": ["A tündér kottát is ad. Mi áll rajta? Rakd ki: furulya!"], "step": {"t": "spell", "words": ["furulya"], "n": 1}},
    {"t": "pet", "place": "cave", "props": [], "cast": [{"id": "emma", "x": 0.2}, {"id": "sarkany", "x": 0.62, "sz": 0.8}],
     "lines": ["Emma furulyázik. A sárkány nagyot ásít."], "prompt": "Simogasd meg a sárkányt, hogy elaludjon!", "who": "sarkany", "times": 3,
     "reply": ["st14_sarkany_horkol"]},
    rep("A sárkány elalszik."),
    {"t": "say", "place": "cave", "props": [{"id": "korona", "x": 0.5, "y": 0.6, "s": 0.2}], "cast": [{"id": "emma", "x": 0.2, "act": "happy"}],
     "lines": ["st14_megvan_korona"]},
    ask("Mit talált meg Emma?", "Emma megtalálta a koronát."),
    {"t": "say", "place": "cave", "props": [], "cast": [{"id": "sarkany", "x": 0.6, "sz": 0.8}, {"id": "emma", "x": 0.2, "act": "surprised"}],
     "lines": ["st14_sarkany_ebred", S("Ne menj el! Mindig egyedül vagyok."), "st14_sarkany_maganyos"]},
    ask("Gonosz a sárkány?", "Nem gonosz. Egyedül van."),
    {"t": "say", "place": "cave", "props": [], "cast": [{"id": "emma", "x": 0.25, "act": "happy"}, {"id": "sarkany", "x": 0.65, "sz": 0.7}],
     "lines": [{"k": "st14_gyere_a_balba", "who": "emma"}]},
    rep("st14_gyere_a_balba"),
    {"t": "step", "lines": ["Írjunk neki meghívót! Most írd le: sárkány!"], "step": {"t": "trace", "word": "sarkany"}},
    {"t": "say", "lines": ["A sárkány elolvassa a meghívót.", "st14_sarkany_elneveti"]},
    {"t": "reward", "lines": ["st14_kaptal_unikornis"]},
]},

# 5 ------------------------------------------------------------------ A sárkány a bálban: nem tud táncolni
# Goal: the dragon came to the ball but dares not come in and cannot dance; with a name card and the wizard's
# magic he learns, and at the end everybody dances (the one meet: each tap makes a guest dance).
{"id": "ch14_bal", "beats": [
    {"t": "say", "place": "ballroom_c", "props": [{"id": "korona", "x": 0.7, "y": 0.45, "s": 0.22}], "cast": [{"id": "kiralylany", "x": 0.3, "sz": 0.6}],
     "lines": ["st14_visszakapta"]},
    rep("st14_visszakapta"),
    {"t": "say", "place": "ballroom_c", "props": [], "cast": [{"id": "emma", "x": 0.2}, {"id": "sarkany", "x": 0.65, "sz": 0.7}],
     "lines": ["A sárkány az ajtóban áll. Nem mer bejönni.", E("Gyere be! Neked is jár névkártya.")]},
    {"t": "step", "lines": ["Rakd ki a névkártyájára: sárkány!"], "step": {"t": "spell", "words": ["sarkany"], "n": 1}},
    {"t": "say", "lines": [S("Köszönöm! De én nem tudok táncolni."), E("Varázslat kell! Hívjunk segítséget!")]},
    {"t": "find", "place": "ballroom_c", "props": [], "cast": three("kiralyfi", "varazslo", "tunder"),
     "prompt": "st14_ki_varazsol", "answer": "varazslo", "among": ["kiralyfi", "tunder"], "reply": ["st14_varazslo_varazsol"]},
    ask("Mit csinál a varázsló?", "A varázsló varázsol."),
    {"t": "say", "place": "ballroom_c", "props": [], "cast": [{"id": "sarkany", "x": 0.5, "sz": 0.8}],
     "lines": ["A csillagok a sárkány lábára hullanak.", "st14_sarkany_tanul_tancolni"]},
    rep("A sárkány táncolni tanul."),
    {"t": "say", "place": "ballroom_c", "props": [{"id": "agyu", "x": 0.6, "y": 0.6, "s": 0.3}], "cast": [{"id": "emma", "x": 0.2, "act": "surprised"}],
     "lines": ["A varázsló az ágyút is megvarázsolja.", "st14_agyu_tuzijatek"]},
    {"t": "step", "lines": ["A tűzijáték betűket ír az égre. Írd le te is: bál!"], "step": {"t": "trace", "word": "bal"}},
    {"t": "say", "place": "ballroom_c", "props": [], "cast": [{"id": "trombita", "x": 0.5, "sz": 0.56}],
     "lines": ["Kezdődhet a tánc!", "st14_trombitas"]},
    {"t": "meet", "place": "ballroom_c", "props": [], "cast": [{"id": "emma", "x": 0.2}, {"id": "kiralyfi", "x": 0.5, "sz": 0.6}, {"id": "sarkany", "x": 0.8, "sz": 0.6}],
     "lines": ["Ki táncol a bálban? Hívd táncolni őket!"], "prompt": "st_erintsd_meg", "who": ["emma", "kiralyfi", "sarkany"], "act": "dance",
     "reply": ["st14_mindenki_tancol"]},
    rep("st14_mindenki_tancol"),
    ask("Kivel táncol Emma?", "Emma a sárkánnyal táncol."),
    {"t": "say", "place": "garden", "night": True, "props": [], "cast": [{"id": "emma", "x": 0.35, "act": "sleep"}, {"id": "cica", "x": 0.7, "act": "sleep"}],
     "lines": ["A bál véget ért. A sárkány boldogan hazarepül.", "st14_pihen_hintan"]},
    rep("Jó éjszakát, sárkány!"),
    {"t": "reward", "night": False, "lines": ["st14_kaptal_tunder_ruha"]},
]},

# 6 ------------------------------------------------------------------ Bábszínház: játsszuk el a mesét
# Goal: Emma tells mama about the dragon, and they play the whole tale as a puppet show for papa and grandpa.
{"id": "ch14_babszinhaz", "beats": [
    {"t": "say", "place": "playroom", "night": False, "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "mama", "x": 0.72}],
     "lines": [E("Mama, tegnap a sárkánnyal táncoltam!"), {"k": "st14_jatsszuk_el", "who": "mama"}]},
    {"t": "say", "place": "playroom", "props": [],
     "cast": [{"id": "bab_2", "x": 0.125, "sz": 0.56}, {"id": "zsinor", "x": 0.375, "sz": 0.56}, {"id": "csako", "x": 0.625, "sz": 0.56}, {"id": "gyuszu", "x": 0.875, "sz": 0.56}],
     "lines": ["Mama hoz bábot, zsinórt, csákót és gyűszűt.", "st14_babokat_csinalunk"]},
    rep("st14_babokat_csinalunk"),
    {"t": "say", "place": "playroom", "props": [], "cast": [{"id": "varazslo", "x": 0.3, "sz": 0.56}, {"id": "sarkany", "x": 0.72, "sz": 0.56}],
     "lines": ["Kész a varázsló báb és a sárkány báb!", "st14_varazslo_pipa"]},
    {"t": "step", "lines": ["Kell egy plakát is. Most írd le: báb!"], "step": {"t": "trace", "word": "bab_2"}},
    {"t": "say", "place": "puppet", "props": [], "cast": [{"id": "papa", "x": 0.25}, {"id": "nagypapa", "x": 0.75, "sz": 0.6}],
     "lines": ["Hol vannak a nézők?", "st14_kartyaznak"]},
    ask("Mit csinál papa és nagypapa?", "Papa és nagypapa kártyáznak."),
    {"t": "step", "lines": [P("Jövünk! De kell nekem jegy?"), "Kell! Rakd ki papa jegyére: papa!"], "step": {"t": "spell", "words": ["papa"], "n": 1}},
    {"t": "say", "place": "puppet", "props": [], "cast": [{"id": "bab_2", "x": 0.5, "sz": 0.6}], "lines": ["st14_kezdodik", "st14_egyszer_volt"]},
    rep("st14_kezdodik"),
    {"t": "find", "place": "puppet", "props": [], "cast": three("sarkany", "kiralyfi", "tunder"),
     "lines": ["A királylánynak szép koronája volt. De valaki elvitte!"], "prompt": "st14_ki_vitte_el", "answer": "sarkany", "among": ["kiralyfi", "tunder"],
     "reply": ["st14_sarkany_vitte", "Elvitte a barlangjába."]},
    ask("Hová vitte a sárkány a koronát?", "A barlangba vitte."),
    {"t": "find", "place": "puppet", "props": [], "cast": three("dob", "furulya", "zongora"),
     "lines": ["Emma utánament. Nem félt, zenélt neki."], "prompt": "st14_mivel_altatta", "answer": "furulya", "among": ["dob", "zongora"], "reply": ["st14_altatodal_szol"]},
    ask("Mit csinál most a sárkány báb?", "A sárkány alszik."),
    {"t": "say", "place": "puppet", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "happy"}, {"id": "mama", "x": 0.7, "act": "happy"}],
     "lines": ["A sárkány felébredt, és eljött a bálba.", "st14_vege", "st14_tapsoljunk"]},
    {"t": "step", "lines": ["Tapsolj a báboknak!"], "step": {"t": "clap", "words": ["sarkany", "korona", "furulya"], "n": 2}},
    rep("st14_vege"),
    {"t": "say", "place": "bedroom", "night": True, "props": [], "cast": [{"id": "emma", "x": 0.4, "act": "sleep"}],
     "lines": ["A bábok is aludni mennek.", "st14_tanultunk", "st14_jo_ejt"]},
    rep("A sárkány is lehet barát."),
    {"t": "reward", "night": False, "lines": ["st14_kaptal_rubin"]},
]},
]
