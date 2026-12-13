# Chapter 3 – "A királyi bál", rewritten as connected stories (rules: see README.md).
# New letters: C (cica, lesson 1) and I (iszik, lesson 2).

E = lambda t: {"k": t, "who": "emma"}
P = lambda t: {"k": t, "who": "papa"}
M = lambda t: {"k": t, "who": "mama"}
C = lambda t: {"k": t, "who": "cica"}
K = lambda t: {"k": t, "who": "kutya"}


def rep(text, **kw):
    return {"t": "repeat", "lines": ["mondd", text], "clip": text, **kw}


def ask(q, a, **kw):
    return {"t": "ask", "lines": [q], "clip": a, **kw}


THREE = [{"id": "papa", "x": 0.2}, {"id": "mama", "x": 0.5}, {"id": "cica", "x": 0.8}]
TRON = {"id": "tron", "e": "🪑", "x": 0.8, "y": 0.58, "s": 0.24, "fixed": True}
T_PIROS = {"id": "t_lufi_piros", "x": 0.72, "y": 0.4, "s": 0.13, "fixed": True}
T_SARGA = {"id": "t_lufi_sarga", "x": 0.8, "y": 0.4, "s": 0.13, "fixed": True}
T_KEK = {"id": "t_lufi_kek", "x": 0.88, "y": 0.4, "s": 0.13, "fixed": True}


def lufi(colour, x, y, s=0.2):
    return {"id": "lufi_" + colour, "x": x, "y": y, "s": s, "say": "c_" + colour, "label": "lufi"}


FLY = [lufi("piros", 0.2, 0.11, 0.18), lufi("kek", 0.4, 0.11, 0.18), lufi("sarga", 0.6, 0.11, 0.18), lufi("zold", 0.8, 0.11, 0.18)]


def fly_cast(dy, emma="sad"):
    return [{"id": "emma", "x": 0.2, "act": emma}, {"id": "cica", "x": 0.55, "dy": dy, "act": "run"}]


LESSONS = [
# 1 ------------------------------------------------------------------ Ajándékok
# Presents before the ball: Emma writes name tags and gives everybody a present; the teddy has none.
{"id": "adj", "beats": [
    {"t": "tap", "place": "throne", "cast": [{"id": "emma", "x": 0.22}, {"id": "cica", "x": 0.8}], "props": [{"id": "gift", "e": "🎁", "x": 0.5, "y": 0.45, "s": 0.24}],
     "lines": ["st_bal_lesz"], "prompt": "st_nyisd_ajandekot", "target": "gift"},
    rep("st_ajandekot_adunk"),
    {"t": "step", "cast": THREE, "props": [], "lines": ["De kié melyik ajándék? Írjunk rá nevet!", "Ez papáé. Rakd ki: papa!"], "step": {"t": "spell", "words": ["papa"], "n": 1}},
    ask("Kinek adod az almát?", "Papának adom."),
    {"t": "drag", "cast": THREE, "lines": ["ladj_1_alma_papa"], "prompt": "st_vidd_oda", "items": ["alma", "banan", "keksz"], "answer": "alma", "to": "papa", "tos": ["papa", "mama", "cica"],
     "then": {"cast": {"papa": {"act": "happy"}}}, "reply": [{"k": "st_koszonom", "who": "papa"}]},
    rep("Tessék, papa!"),
    {"t": "count", "cast": THREE, "lines": [M("És én mit kapok?")], "prompt": "ladj_2_banan_mama", "item": "banan", "n": 2, "to": "mama", "tos": ["papa", "mama", "cica"],
     "then": {"cast": {"mama": {"act": "happy"}}}, "reply": [{"k": "st_koszonom", "who": "mama"}]},
    ask("Hány banánt adtál mamának?", "Két banánt adtam."),
    {"t": "step", "lines": [C("Miau! És az enyém?"), "A cica ajándékára is írunk nevet. Cica. Milyen betűvel kezdődik?"], "step": {"t": "letter", "l": "c", "word": "cica"}},
    {"t": "step", "lines": ["Most írd rá a nevét: cica!"], "step": {"t": "trace", "word": "cica"}},
    {"t": "drag", "cast": THREE, "prompt": "ladj_1_keksz_cica", "items": ["tojas", "keksz", "korte"], "answer": "keksz", "to": "cica", "tos": ["papa", "mama", "cica"],
     "then": {"cast": {"cica": {"act": "eat"}}}, "reply": [{"k": "st_miau_koszonom", "who": "cica"}]},
    rep("st_miau_koszonom"),
    {"t": "count", "cast": [{"id": "papa", "x": 0.14, "sz": 0.74}, {"id": "mama", "x": 0.38, "sz": 0.74}, {"id": "cica", "x": 0.62, "sz": 0.74}, {"id": "kutya", "x": 0.86, "sz": 0.74, "act": "run"}],
     "lines": [K("Vau! Én is kérek ajándékot!")], "prompt": "ladj_3_tojas_kutya", "item": "tojas", "n": 3, "to": "kutya", "tos": ["papa", "mama", "cica", "kutya"],
     "then": {"cast": {"kutya": {"act": "happy"}}}, "reply": [K("Vau! Köszönöm!")]},
    {"t": "say", "cast": [{"id": "papa", "x": 0.14, "sz": 0.74}, {"id": "mama", "x": 0.38, "sz": 0.74}, {"id": "kutya", "x": 0.62, "sz": 0.74}, {"id": "maci", "x": 0.86, "sz": 0.74, "act": "sad"}],
     "lines": ["st_maci_szomoru"]},
    ask("Ki szomorú?", "A maci szomorú."),
    {"t": "step", "lines": ["Van még egy ajándék! Írjuk rá a maci nevét.", "Rakd ki: maci!"], "step": {"t": "spell", "words": ["maci"], "n": 1}},
    {"t": "drag", "prompt": "ladj_1_korte_maci", "items": ["alma", "korte", "tojas"], "answer": "korte", "to": "maci", "tos": ["papa", "mama", "kutya", "maci"],
     "then": {"cast": {"maci": {"act": "dance"}}}, "reply": [{"k": "st_koszonom", "who": "maci"}]},
    rep("Tessék, maci! Ez a tiéd."),
    {"t": "reward", "lines": ["st_kaptal_palast"]},
]},

# 2 ------------------------------------------------------------------ Mit adott Emma?
# The cat tells mama about the presents but mixes everything up; the child corrects it for mama's diary.
{"id": "adott", "beats": [
    {"t": "say", "place": "bedroom", "cast": [{"id": "mama", "x": 0.3}, {"id": "cica", "x": 0.72}], "props": [],
     "lines": [M("Milyen volt az ajándékozás?"), {"k": "st_mama_figyelj", "who": "cica"}]},
    rep("st_mama_figyelj"),
    {"t": "say", "cast": [{"id": "mama", "x": 0.18}, {"id": "cica", "x": 0.5}, {"id": "kutya", "x": 0.82, "act": "sad"}],
     "lines": [{"k": "lado_1_alma_kutya", "who": "cica"}, {"k": "st_nem_nekem", "who": "kutya"}]},
    {"t": "find", "cast": [{"id": "papa", "x": 0.2}, {"id": "kutya", "x": 0.5}, {"id": "maci", "x": 0.8}], "lines": ["A cica rosszul emlékszik. Segíts neki!"], "prompt": "lkinek_alma", "answer": "papa", "among": ["kutya", "maci"],
     "then": {"cast": {"papa": {"act": "happy"}}}, "reply": ["lado_1_alma_papa"]},
    {"t": "step", "cast": [{"id": "mama", "x": 0.3}, {"id": "cica", "x": 0.72}], "lines": [{"k": "st_buta_cica", "who": "mama"}, M("Beírom a naplóba, kinek mit adott Emma."), "Rakd ki: papa!"],
     "step": {"t": "spell", "words": ["papa"], "n": 1}},
    {"t": "say", "lines": [C("Miau! Mama három almát kapott!"), M("Almát? Én nem almát kaptam!")]},
    {"t": "find", "cast": [{"id": "mama", "x": 0.8}], "props": [{"id": "alma", "n": 1, "x": 0.2, "y": 0.24, "s": 0.24}, {"id": "banan", "n": 2, "x": 0.5, "y": 0.24, "s": 0.24}, {"id": "tojas", "n": 3, "x": 0.3, "y": 0.52, "s": 0.24}],
     "prompt": "lmitad_mama", "answer": "banan", "then": {"props": [], "cast": {"mama": {"act": "happy"}}}, "reply": ["lado_2_banan_mama"]},
    ask("Hány banánt adott Emma mamának?", "Két banánt adott."),
    {"t": "find", "cast": [{"id": "kutya", "x": 0.8}], "props": [{"id": "keksz", "n": 2, "x": 0.2, "y": 0.24, "s": 0.24}, {"id": "tojas", "n": 3, "x": 0.5, "y": 0.24, "s": 0.24}, {"id": "alma", "n": 1, "x": 0.3, "y": 0.52, "s": 0.24}],
     "lines": [K("Vau! És én mit kaptam?")], "prompt": "lmitad_kutya", "answer": "tojas", "then": {"props": [], "cast": {"kutya": {"act": "happy"}}}, "reply": ["lado_3_tojas_kutya"]},
    rep("Három tojást adott a kutyának."),
    {"t": "find", "props": [], "cast": [{"id": "papa", "x": 0.2}, {"id": "mama", "x": 0.5}, {"id": "maci", "x": 0.8}], "lines": ["A cica azt mondja: a körtét én kaptam!", "Nem, cica! Nem te kaptad."],
     "prompt": "lkinek_korte", "answer": "maci", "among": ["papa", "mama"], "then": {"cast": {"maci": {"act": "dance"}}}, "reply": ["lado_1_korte_maci"]},
    ask("Mit adott Emma a macinak?", "Emma körtét adott."),
    {"t": "step", "cast": [{"id": "mama", "x": 0.3}, {"id": "cica", "x": 0.72}], "lines": [M("Ezt is beírom a naplóba.")], "step": {"t": "trace", "word": "maci"}},
    {"t": "say", "cast": [{"id": "mama", "x": 0.3}, {"id": "cica", "x": 0.72, "act": "drink"}], "lines": [C("Miau! Kiszáradt a szám a sok meséléstől!"), "ltg_cica_tej"]},
    {"t": "step", "lines": [M("A napló végére: a cica tejet iszik."), "Iszik. Milyen betűvel kezdődik?"], "step": {"t": "letter", "l": "i", "word": "iszik"}},
    {"t": "tap", "place": "bedroom", "cast": [{"id": "emma", "x": 0.25}, {"id": "cica", "x": 0.75, "act": "happy"}], "props": [{"id": "gift", "e": "🎁", "x": 0.5, "y": 0.6, "s": 0.2}],
     "lines": ["st_cica_hozott"], "prompt": "st_nyisd_ajandekot", "target": "gift",
     "then": {"props": [{"id": "gift", "e": "💎", "x": 0.5, "y": 0.5, "s": 0.2}], "cast": {"emma": {"act": "happy"}}}},
    ask("Ki hozott ajándékot Emmának?", "A cica hozott ajándékot."),
    rep("Köszönöm, cica!"),
    {"t": "reward", "lines": ["st_kaptal_fulbevalo"]},
]},

# 3 ------------------------------------------------------------------ Színes bál
# The ballroom is grey: they tie balloons to the throne, the cat flies off with the rest and is rescued.
{"id": "szinek", "beats": [
    {"t": "say", "place": "ballroom", "cast": [{"id": "emma", "x": 0.3, "act": "sad"}, {"id": "cica", "x": 0.72}], "props": [], "lines": ["st_szurke"]},
    {"t": "meet", "cast": [{"id": "emma", "x": 0.2}, {"id": "cica", "x": 0.82}], "lines": [E("Nézd, cica, lufik! Milyen színűek?")], "prompt": "st_erintsd_lufikat",
     "props": [lufi("piros", 0.2, 0.2), lufi("kek", 0.4, 0.3), lufi("sarga", 0.6, 0.2), lufi("zold", 0.8, 0.3)],
     "who": ["lufi_piros", "lufi_kek", "lufi_sarga", "lufi_zold"], "say": {"lufi_piros": "c_piros", "lufi_kek": "c_kek", "lufi_sarga": "c_sarga", "lufi_zold": "c_zold"}},
    ask("Milyen színű a lufi?", "A lufi piros.", cast=[{"id": "emma", "x": 0.2}], props=[lufi("piros", 0.55, 0.2, 0.3)]),
    {"t": "step", "lines": ["Írjuk fel a színét a bál plakátjára: piros!"], "step": {"t": "trace", "word": "piros"}},
    rep("st_kossuk_lufit", props=[]),
    {"t": "find", "cast": [{"id": "emma", "x": 0.2}], "props": [TRON, lufi("piros", 0.18, 0.18), lufi("kek", 0.4, 0.26), lufi("sarga", 0.62, 0.18), lufi("zold", 0.4, 0.06, 0.14)],
     "prompt": "qc_piros", "answer": "lufi_piros", "then": {"dropProps": ["lufi_piros"], "addProps": [T_PIROS]}},
    {"t": "find", "prompt": "qc_sarga", "answer": "lufi_sarga", "props": [TRON, T_PIROS, lufi("kek", 0.4, 0.26), lufi("sarga", 0.18, 0.18), lufi("zold", 0.6, 0.12)],
     "then": {"dropProps": ["lufi_sarga"], "addProps": [T_SARGA]}},
    {"t": "find", "prompt": "qc_kek", "answer": "lufi_kek", "props": [TRON, T_PIROS, T_SARGA, lufi("zold", 0.22, 0.2), lufi("kek", 0.5, 0.16)],
     "then": {"dropProps": ["lufi_kek"], "addProps": [T_KEK]}},
    {"t": "say", "place": "ballroom", "cast": fly_cast(-0.26), "props": FLY, "lines": [C("Miau! Én is kérek lufit!"), "st_cica_elrepul"]},
    ask("Ki repül el?", "A cica repül el."),
    {"t": "find", "cast": fly_cast(-0.26), "props": FLY, "lines": [E("Pukkasszuk ki a lufikat!")], "prompt": "st_pukkaszd_piros", "answer": "lufi_piros",
     "then": {"dropProps": ["lufi_piros"], "cast": {"cica": {"dy": -0.195}}}, "reply": []},
    {"t": "find", "cast": fly_cast(-0.195), "props": FLY[1:], "prompt": "st_pukkaszd_kek", "answer": "lufi_kek",
     "then": {"dropProps": ["lufi_kek"], "cast": {"cica": {"dy": -0.13}}}, "reply": []},
    {"t": "find", "cast": fly_cast(-0.13), "props": FLY[2:], "prompt": "st_pukkaszd_sarga", "answer": "lufi_sarga",
     "then": {"dropProps": ["lufi_sarga"], "cast": {"cica": {"dy": -0.065}}}, "reply": []},
    {"t": "find", "cast": fly_cast(-0.065, "idle"), "props": FLY[3:], "prompt": "st_pukkaszd_zold", "answer": "lufi_zold",
     "then": {"props": [], "cast": {"cica": {"dy": 0, "x": 0.42, "act": "happy"}, "emma": {"act": "happy"}}}, "reply": ["st_megvan_cica"]},
    ask("Megvan a cica?", "Igen, megvan a cica!", cast=[{"id": "emma", "x": 0.2, "act": "happy"}, {"id": "cica", "x": 0.42, "act": "happy"}], props=[]),
    {"t": "step", "lines": [E("Cica, te ne repülj el többet!"), "Írjuk a trónra, ki ül itt a bálon. Rakd ki: cica!"], "step": {"t": "spell", "words": ["cica"], "n": 1}},
    {"t": "meet", "place": "ballroom", "props": [], "cast": [{"id": "piros_alma", "x": 0.14, "sz": 0.6}, {"id": "zold_alma", "x": 0.38, "sz": 0.6}, {"id": "sarga_banan", "x": 0.62, "sz": 0.6}, {"id": "zold_korte", "x": 0.86, "sz": 0.6}],
     "lines": ["Jönnek a vendégek! Mit esznek?", "st_gyumolcs_a_balra"], "prompt": "st_erintsd_meg", "who": ["piros_alma", "zold_alma", "sarga_banan", "zold_korte"],
     "say": {"piros_alma": "lnev_piros_alma", "zold_alma": "lnev_zold_alma", "sarga_banan": "lnev_sarga_banan", "zold_korte": "lnev_zold_korte"}, "act": "happy"},
    {"t": "find", "lines": ["A piros almát a trónra tesszük, a királynak."], "prompt": "lhol_piros_alma", "answer": "piros_alma", "among": ["zold_alma", "sarga_banan", "zold_korte"], "reply": ["lnev_piros_alma"]},
    {"t": "say", "place": "ballroom_c", "props": [], "cast": [{"id": "emma", "x": 0.3, "act": "dance"}, {"id": "cica", "x": 0.7, "act": "dance"}], "lines": ["st_szep_terem"]},
    rep("st_szep_terem"),
    {"t": "reward", "lines": ["st_valaszd_szint"]},
]},
]
