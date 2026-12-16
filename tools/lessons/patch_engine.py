"""Engine changes for connected-story lessons (applied to app.js text).

- "ask" beat: a character asks a question (lines), she answers out loud, then the voice gives the
  model answer (clip). Works with and without the microphone, and with "Say it after me" off.
- Listening time grows with the length of what she has to say (was a fixed 3 seconds).
"""

def rep(src, old, new, count=1):
    n = src.count(old)
    if n != count:
        raise SystemExit(f"patch_engine: expected {count} match(es), found {n}: {old[:90]!r}")
    return src.replace(old, new)


def patch(src):
    # preload the audio an ask beat needs
    src = rep(src,
        'if (b.t === "repeat") ["mondd", "tejossz", "hallgasd", b.clip].forEach(k);',
        'if (b.t === "repeat") ["mondd", "tejossz", "hallgasd", b.clip].forEach(k);\n'
        '      if (b.t === "ask") ["tejossz", "hallgasd", b.clip].forEach(k);')
    # beat flow: ask behaves like repeat (question first, then she speaks)
    src = rep(src,
        'if (beat.t === "repeat" && s.echo === false) return void next();',
        'if (beat.t === "repeat" && s.echo === false) return void next();\n'
        '        if (beat.t === "ask" && s.echo === false) {\n'
        '          await talk(beat.lines);\n'
        '          if (!live || !alive.current) return;\n'
        '          await sleep(listenFor(beat.clip));\n'
        '          if (!live || !alive.current) return;\n'
        '          await talk([beat.clip]);\n'
        '          await sleep(700);\n'
        '          return void (live && alive.current && next());\n'
        '        }')
    src = rep(src,
        '        if (beat.t === "repeat") {\n          if (live) setPhase("act");',
        '        if (beat.t === "repeat" || beat.t === "ask") {\n          if (live) setPhase("act");')
    # render: Echo for ask; after she answers, the model answer
    src = rep(src,
        'beat.t === "repeat"\n          ? h(View, { style: { flex: 1 } }, sceneBody, phase === "act" ? h(Echo, { key: "echo" + bi, clip: beat.clip, onDone: () => win(null, [], true) }) : null)',
        '(beat.t === "repeat" || beat.t === "ask")\n          ? h(View, { style: { flex: 1 } }, sceneBody, phase === "act" ? h(Echo, { key: "echo" + bi, clip: beat.clip, answer: beat.t === "ask", onDone: () => win(null, beat.t === "ask" ? [beat.clip] : [], true) }) : null)')
    # listening time from the length of the line
    src = rep(src,
        '  let micBlocked = false;\n  function Echo({ clip, onDone }) {',
        '  let micBlocked = false;\n'
        '  // How long to wait for her: short words 3 s, longer sentences up to 9 s.\n'
        '  const listenFor = (clip) => {\n'
        '    const words = String(textOf(clip) || "").split(/\\s+/).filter(Boolean).length;\n'
        '    return Math.min(9000, Math.max(3000, 1500 + 750 * words));\n'
        '  };\n'
        '  function Echo({ clip, answer, onDone }) {')
    src = rep(src,
        '      await speak("tejossz");\n      await sleep(3500);\n      finish();',
        '      await speak("tejossz");\n      await sleep(listenFor(clip) + 500);\n      finish();')
    src = rep(src,
        'const mic = Mic.useMic(() => ((micBlocked = true), speak(clip).then(() => sleep(3000)).then(finish)), finish);',
        'const mic = Mic.useMic(() => ((micBlocked = true), (answer ? sleep(listenFor(clip)) : speak(clip).then(() => sleep(listenFor(clip)))).then(finish)), finish, listenFor(clip));')
    src = rep(src, 'const guard = setTimeout(finish, 20000);', 'const guard = setTimeout(finish, 20000 + listenFor(clip));')
    # recorder: listen for the given time (default 3 s as before)
    src = rep(src, '_e.useMic=function(e,n){', '_e.useMic=function(e,n,m){')
    src = rep(src, 'for(let e=0;e<30;e++){await new Promise(e=>setTimeout(e,100))', 'for(let e=0;e<(m?Math.ceil(m/100):30);e++){await new Promise(e=>setTimeout(e,100))')
    # tracing in a lesson always shows the guide she is used to (numbered start dots, arrows, the demo);
    # it used to get harder each time a lesson was replayed, and at the third play the guide vanished
    src = rep(src, 'H = Math.max(b.writeLevel ?? 1, S),', 'H = b.writeLevel ?? 1,')
    src = rep(src, 'N = Math.max(g.writeLevel ?? 1, c),', 'N = g.writeLevel ?? 1,')
    return src
