import re,hashlib,subprocess
R='/home/user/magyar-kaland/'
subprocess.run(['git','-C',R,'checkout','-q','ca660f352baa157fdc937b6e0b71ce6df41dbce2','--','app.js'],check=True)
s=open(R+'app.js').read()
fx=open('fx.js').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
F='__r(7005)'
rep('}, 7004, [89, 146, 234, 224, 140, 316, 314, 313, 1000, 22, 255, 6001, 5626, 5623]);\n__r(3);','}, 7004, [89, 146, 234, 224, 140, 316, 314, 313, 1000, 22, 255, 6001, 5626, 5623]);\n'+fx+'__r(3);')
rep('const sceneBody = h(Scene, { world, geo, beat,','const sceneBody = h(Scene, { fx: '+F+'.on(lesson.id), world, geo, beat,')
rep('function Scene({ world, geo, beat,','function Scene({ fx, world, geo, beat,')
rep('''h(Art, { xml: artXml("bg-" + world.place, bgMake), w, ht: H })));''','''fx ? h('''+F+'''.Camera, null, h(Art, { xml: artXml("bg-" + world.place, bgMake), w, ht: H })) : h(Art, { xml: artXml("bg-" + world.place, bgMake), w, ht: H })));
      if (fx) kids.push(h('''+F+'''.Back, { key: "fxb", place: world.place, night: !!world.night, w, H, ground }));''')
a='''"answer" : "prop-" + p.id }, inner))),'''
rep(a,'''"answer" : "prop-" + p.id }, fx && p.id === "gate" ? h('''+F+'''.Gate, { size }) : inner))),''')
old='''            h(Pl.PopIn, null, h(Pl.Pulse, { on: hint }, h(UI.Bouncy, { onPress: () => tapActor(c.id), label: L.entName(c.id), testID: hint || (act && beat.t === "find" && beat.answer === c.id) || (act && beat.tos && held && beat.to === c.id) || (act && beat.t === "copy" && held && beat.copies[c.id] && !done[c.id]) ? "answer" : "actor-" + c.id },
              h(Actor, { id: c.id, size: As, act: c.act, kick: kicks[c.id] ?? 0, outfit, wear: c.wear })))),'''
new='''            fx ? h('''+F+'''.Shadow, { size: As, delay: c.x * 3 }) : null,
            h(fx && HAS_ART[c.id] ? React.Fragment : Pl.PopIn, null, h(Pl.Pulse, { on: hint }, h(UI.Bouncy, { onPress: () => tapActor(c.id), label: L.entName(c.id), testID: hint || (act && beat.t === "find" && beat.answer === c.id) || (act && beat.tos && held && beat.to === c.id) || (act && beat.t === "copy" && held && beat.copies[c.id] && !done[c.id]) ? "answer" : "actor-" + c.id },
              fx && HAS_ART[c.id] ? h('''+F+'''.Actor, { id: c.id, size: As, act: c.act ?? "idle", mood: ART_NS.ART.MOOD[c.act] ?? "idle", kick: kicks[c.id] ?? 0, xml: (m) => charXml(c.id, m, outfit), speaker: cap?.who === c.id, said: cap?.text, x: c.x, sceneW: w, over: [
                ...(["angry", "scared", "surprised", "drive", "sail", "fly", "run"].includes(c.act) && ACT_FX[c.act] ? [h(View, { key: "afx", style: { position: "absolute", top: -As * 0.04, right: -As * 0.06 } }, h(PicOr, { e: ACT_FX[c.act], size: As * 0.26 }))] : []),
                ...(c.wear ?? []).flatMap((wi) => ((c.id === "emma" ? WEAR_POS.emma : WEAR_POS.other)[wi] ?? []).map(([wx, wy, f], k) => h(View, { key: wi + k, style: { position: "absolute", left: wx * As - (f * As) / 2, top: wy * As } }, h(L.EntityPic, { id: wi, size: f * As })))),
              ] }) : h(Actor, { id: c.id, size: As, act: c.act, kick: kicks[c.id] ?? 0, outfit, wear: c.wear })))),'''
rep(old,new)
rep('''backgroundColor: world.night ? "#2B2D5B" : P.bg }, onLayout }, ...kids,''','''backgroundColor: world.night ? "#2B2D5B" : P.bg }, onLayout }, ...(fx ? [h('''+F+'''.Stage, { key: "stage", place: world.place, night: !!world.night }, ...kids)] : kids),
        fx && geo ? h('''+F+'''.Front, { key: "fxf", place: world.place, night: !!world.night, w: geo.w, H: geo.h, ground: geo.ground }) : null,''')

old2='''out ? h(View, { pointerEvents: "none", style: { position: "absolute", top: -size * 0.45 } }, h(Actor, { id: sp.hide, size: size * 0.8, act: "happy", kick: kicks[sp.hide] ?? 0 })) : null,'''
new2='''out ? h(View, { pointerEvents: "none", style: { position: "absolute", top: -size * 0.45 } }, fx && HAS_ART[sp.hide] ? h('''+F+'''.JumpOut, { size: size * 0.8 }, h('''+F+'''.Actor, { id: sp.hide, size: size * 0.8, act: "happy", mood: "happy", kick: kicks[sp.hide] ?? 0, xml: (m) => charXml(sp.hide, m, outfit), speaker: cap?.who === sp.hide, said: cap?.text, noWalk: true })) : h(Actor, { id: sp.hide, size: size * 0.8, act: "happy", kick: kicks[sp.hide] ?? 0 })) : null,'''
rep(old2,new2)
rep('''sp.pic ? h(L.EntityPic, { id: sp.pic, size }) : h(Thing, { id: "spot", e: sp.e, size }))),''', '''fx ? h('''+F+'''.Spot, { delay: i }, sp.pic ? h(L.EntityPic, { id: sp.pic, size }) : h(Thing, { id: "spot", e: sp.e, size })) : sp.pic ? h(L.EntityPic, { id: sp.pic, size }) : h(Thing, { id: "spot", e: sp.e, size }))),''')
open(R+'app.js','w').write(s)
hsh=hashlib.sha1(s.encode()).hexdigest()[:10]
for f in ('index.html','sw.js'):
    t=open(R+f).read(); open(R+f,'w').write(re.sub(r'app\.js\?v=[0-9a-f]{10}','app.js?v='+hsh,t))
print('ok',hsh)
