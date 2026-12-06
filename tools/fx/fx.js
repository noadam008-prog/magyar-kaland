// Scene lighting, depth and ambient motion for Kaland scenes: drifting clouds, sun rays, light from the windows,
// floating dust, candle glow, stars and fireflies at night, soft shadows under the characters, a slow camera
// drift, a light sweep when the place changes and sparkles where she taps. Everything here is decoration:
// it never takes a touch and is switched off when the device asks for reduced motion.
__d(function (g, r, i, a, m, e, d) {
  "use strict";
  const React = r(d[0]);
  const { useMemo, useRef, useEffect } = React;
  const el = React.createElement;
  const CSS = `
.mk{position:absolute;pointer-events:none}
.mk-fill{position:absolute;left:0;top:0;right:0;bottom:0;pointer-events:none;overflow:hidden}
@keyframes mk-kb{0%{transform:scale(1) translate(0,0)}100%{transform:scale(1.03) translate(-.5%,-.4%)}}
.mk-kb{animation:mk-kb 16s ease-in-out infinite alternate;transform-origin:50% 60%;will-change:transform}
@keyframes mk-cloud{0%{transform:translateX(-140px)}100%{transform:translateX(var(--w))}}
.mk-cloud{animation:mk-cloud linear infinite;will-change:transform;filter:blur(.4px)}
@keyframes mk-spin{to{transform:rotate(360deg)}}
@keyframes mk-glow{0%,100%{opacity:.55;transform:scale(1)}50%{opacity:.9;transform:scale(1.12)}}
@keyframes mk-beam{0%,100%{opacity:.32}50%{opacity:.62}}
.mk-beam{animation:mk-beam 7s ease-in-out infinite;mix-blend-mode:soft-light;will-change:opacity}
.mk-beam2{animation:mk-beam 7s ease-in-out infinite;mix-blend-mode:screen;will-change:opacity}
@keyframes mk-mote{0%{transform:translate(0,0) scale(.6);opacity:0}15%{opacity:var(--o)}85%{opacity:var(--o)}100%{transform:translate(var(--dx),var(--dy)) scale(1.1);opacity:0}}
.mk-mote{border-radius:50%;animation:mk-mote linear infinite;will-change:transform,opacity}
@keyframes mk-flick{0%,100%{opacity:.75;transform:scale(1)}20%{opacity:.95;transform:scale(1.12)}45%{opacity:.6;transform:scale(.94)}70%{opacity:.9;transform:scale(1.08)}}
.mk-flick{animation:mk-flick 1.7s ease-in-out infinite;mix-blend-mode:screen}
@keyframes mk-twinkle{0%,100%{opacity:.25;transform:scale(.7)}50%{opacity:1;transform:scale(1.15)}}
@keyframes mk-fly{0%{transform:translate(0,0)}25%{transform:translate(var(--ax),var(--ay))}50%{transform:translate(var(--bx),var(--by))}75%{transform:translate(var(--cx),var(--cy))}100%{transform:translate(0,0)}}
@keyframes mk-flap{0%,100%{transform:scaleY(1)}50%{transform:scaleY(.35)}}
@keyframes mk-bird{0%{transform:translate(-40px,0)}50%{transform:translate(calc(var(--w)*.5),-18px)}100%{transform:translate(calc(var(--w) + 40px),6px)}}
@keyframes mk-sweep{0%{transform:translateX(-160%) skewX(-18deg);opacity:0}15%{opacity:.85}100%{transform:translateX(420%) skewX(-18deg);opacity:0}}
.mk-sweep{animation:mk-sweep 1.25s cubic-bezier(.3,.1,.3,1) 1 both;mix-blend-mode:screen}
@keyframes mk-open{0%{opacity:.75}100%{opacity:0}}
.mk-open{animation:mk-open .7s ease-out 1 both}
@keyframes mk-breathe{0%,100%{transform:scaleY(1) scaleX(1)}50%{transform:scaleY(1.022) scaleX(.992)}}
.mk-breathe{animation:mk-breathe 3.4s ease-in-out infinite;transform-origin:50% 100%;will-change:transform}
@keyframes mk-shadow{0%,100%{transform:scaleX(1);opacity:.5}50%{transform:scaleX(.95);opacity:.42}}
.mk-shadow{animation:mk-shadow 3.4s ease-in-out infinite}
@keyframes mk-p{0%{transform:translate(0,0) scale(1);opacity:1}100%{transform:translate(var(--dx),var(--dy)) scale(.2);opacity:0}}
@keyframes mk-ring{0%{transform:scale(.2);opacity:.8}100%{transform:scale(1.7);opacity:0}}
.mk-rig{position:relative;pointer-events:none}
.mk-rig .ly{position:absolute;left:0;top:0;width:100%;height:100%}
.mk-rig .ly svg{width:100%;height:100%;overflow:visible;display:block}
.mk-rig .ly.off{opacity:0}
.mk-pose{width:100%;height:100%;transform-origin:50% 100%;filter:drop-shadow(0 3px 3px rgba(60,30,90,.2))}
.mk-rig g{transform-box:view-box}
@keyframes rg-breathe{0%,100%{transform:scaleY(1)}50%{transform:scaleY(1.018)}}
.rg-body{transform-origin:100px 196px;animation:rg-breathe 3.4s ease-in-out infinite}
@keyframes rg-head{0%,100%{transform:rotate(-2.2deg)}50%{transform:rotate(2.2deg)}}
.rg-head{transform-origin:100px 124px;animation:rg-head 4.6s ease-in-out infinite}
@keyframes rg-talk{0%,100%{transform:translateY(0) rotate(-2.5deg)}50%{transform:translateY(-3px) rotate(3deg)}}
.talk .rg-head{animation:rg-talk .42s ease-in-out infinite}
@keyframes rg-shake{0%,100%{transform:rotate(0)}15%{transform:rotate(-13deg)}35%{transform:rotate(13deg)}55%{transform:rotate(-11deg)}75%{transform:rotate(9deg)}}
.g-shake .rg-head{animation:rg-shake .9s ease-in-out 2}
@keyframes rg-nod{0%,100%{transform:translateY(0) rotate(0)}30%{transform:translateY(7px) rotate(4deg)}60%{transform:translateY(-2px) rotate(-2deg)}}
.g-nod .rg-head{animation:rg-nod .6s ease-in-out 3}
@keyframes rg-armL{0%,100%{transform:rotate(3deg)}50%{transform:rotate(-3deg)}}
@keyframes rg-armR{0%,100%{transform:rotate(-3deg)}50%{transform:rotate(3deg)}}
.rg-armL{animation:rg-armL 3.4s ease-in-out infinite}
.rg-armR{animation:rg-armR 3.4s ease-in-out infinite}
@keyframes rg-gest{0%,100%{transform:rotate(-38deg)}50%{transform:rotate(-62deg)}}
.talk .rg-armR{animation:rg-gest .84s ease-in-out infinite}
@keyframes rg-wave{0%,100%{transform:rotate(-128deg)}50%{transform:rotate(-164deg)}}
.act-wave .rg-armR{animation:rg-wave .44s ease-in-out infinite}
.act-wave .rg-head{animation:rg-talk .88s ease-in-out infinite}
@keyframes rg-upL{0%,100%{transform:rotate(140deg)}50%{transform:rotate(160deg)}}
@keyframes rg-upR{0%,100%{transform:rotate(-140deg)}50%{transform:rotate(-160deg)}}
.act-happy .rg-armL,.act-dance .rg-armL{animation:rg-upL .5s ease-in-out infinite}
.act-happy .rg-armR,.act-dance .rg-armR{animation:rg-upR .5s ease-in-out infinite}
@keyframes rg-hop{0%,100%{transform:translateY(0) scale(1,1)}12%{transform:translateY(0) scale(1.06,.93)}45%{transform:translateY(-13%) scale(.97,1.05)}80%{transform:translateY(0) scale(1.05,.95)}}
.act-happy .mk-pose,.act-dance .mk-pose,.act-run .mk-pose{animation:rg-hop .72s ease-in-out infinite}
@keyframes rg-sadhead{0%,100%{transform:translateY(5px) rotate(9deg)}50%{transform:translateY(7px) rotate(7deg)}}
.act-sad .rg-head{animation:rg-sadhead 2.6s ease-in-out infinite}
.act-sad .rg-armL{animation:none;transform:rotate(-4deg)}
.act-sad .rg-armR{animation:none;transform:rotate(4deg)}
@keyframes rg-tear{0%{transform:translateY(0) scale(.5);opacity:0}15%{opacity:1}100%{transform:translateY(calc(var(--s)*.42)) scale(1);opacity:0}}
.rg-tear{position:absolute;width:7%;height:9%;background:#74C0FC;border:1.5px solid #1C7ED6;border-radius:50% 50% 50% 50%/62% 62% 40% 40%;animation:rg-tear 1.5s ease-in infinite}
@keyframes rg-sleeppose{0%,100%{transform:rotate(9deg) scale(1)}50%{transform:rotate(9deg) scale(1.03)}}
.act-sleep .mk-pose{animation:rg-sleeppose 3s ease-in-out infinite}
.act-sleep .rg-head{animation:none;transform:translateY(5px) rotate(8deg)}
@keyframes rg-z{0%{transform:translate(0,0) scale(.5);opacity:0}20%{opacity:1}100%{transform:translate(calc(var(--s)*.22),calc(var(--s)*-.5)) scale(1.3);opacity:0}}
.rg-z{position:absolute;right:8%;top:8%;font:900 22px system-ui,sans-serif;color:#fff;text-shadow:0 0 4px #5C6BC0,0 1px 0 #5C6BC0;animation:rg-z 2.7s ease-out infinite}
@keyframes rg-heart{0%{transform:translate(0,0) scale(.3);opacity:0}20%{opacity:1}100%{transform:translate(var(--hx),calc(var(--s)*-.62)) scale(1.1);opacity:0}}
.rg-heart{position:absolute;top:14%;width:13%;height:13%;animation:rg-heart 1.7s ease-out infinite}
@keyframes rg-lap{0%,100%{transform:translateY(10px) rotate(13deg)}50%{transform:translateY(17px) rotate(17deg)}}
.act-drink .rg-head,.act-eat .rg-head{animation:rg-lap .5s ease-in-out infinite}
@keyframes rg-tail{0%,100%{transform:rotate(-9deg)}50%{transform:rotate(13deg)}}
.rg-tail{animation:rg-tail 1.9s ease-in-out infinite}
.fast .rg-tail,.act-happy .rg-tail,.talk .rg-tail{animation-duration:.34s}
@keyframes rg-waddle{0%,100%{transform:rotate(-6deg) translateY(0)}25%{transform:rotate(0) translateY(-5%)}50%{transform:rotate(6deg) translateY(0)}75%{transform:rotate(0) translateY(-5%)}}
.walk .mk-pose{animation:rg-waddle .42s linear infinite}
@keyframes gt-glow{0%,100%{opacity:.75}50%{opacity:1}}
.mk-gate svg{width:100%;height:100%;overflow:visible;display:block}
.mk-gate g{transform-box:view-box}
.mk-gate .dl,.mk-gate .dr{transition:transform .9s cubic-bezier(.3,1.2,.4,1)}
.mk-gate .dl{transform-origin:78px 160px}
.mk-gate .dr{transform-origin:122px 160px}
.mk-gate.open .dl{transform:scaleX(.12) skewY(8deg)}
.mk-gate.open .dr{transform:scaleX(.12) skewY(-8deg)}
.mk-gate .in{opacity:0;transition:opacity .5s}
.mk-gate.open .in{opacity:1;animation:gt-glow 1s ease-in-out infinite}
@keyframes gt-flag{0%,100%{transform:skewY(0) scaleX(1)}50%{transform:skewY(-8deg) scaleX(.86)}}
.mk-gate .fl{animation:gt-flag 1.1s ease-in-out infinite}
@keyframes sp-rustle{0%,84%,100%{transform:rotate(0) scale(1,1)}87%{transform:rotate(-5deg) scale(1.03,.97)}90%{transform:rotate(5deg) scale(.98,1.02)}93%{transform:rotate(-3deg)}96%{transform:rotate(2deg)}}
.mk-spot{transform-origin:50% 100%;animation:sp-rustle 4.2s ease-in-out infinite}
@keyframes mk-jump{0%{transform:translateY(70%) scale(.25);opacity:0}18%{opacity:1}48%{transform:translateY(-38%) scale(.96,1.06)}74%{transform:translateY(0) scale(1.1,.88)}88%{transform:translateY(-5%) scale(.97,1.03)}100%{transform:translateY(0) scale(1)}}
.mk-jump{transform-origin:50% 100%;animation:mk-jump .8s cubic-bezier(.3,.7,.4,1) both}
@keyframes mk-puff{0%{transform:translate(0,0) scale(.3);opacity:.95}100%{transform:translate(var(--dx),var(--dy)) scale(1.2);opacity:0}}
.mk-puff{position:absolute;border-radius:50%;animation:mk-puff .7s ease-out both;pointer-events:none}
@keyframes mk-fall{0%{transform:translate(0,0) rotate(0)}100%{transform:translate(var(--dx),var(--h)) rotate(var(--r))}}
@keyframes mk-rise{0%{transform:translate(0,0);opacity:0}10%{opacity:1}100%{transform:translate(var(--dx),var(--h));opacity:0}}
@keyframes mk-shoot{0%,80%{transform:translate(0,0) rotate(20deg);opacity:0}83%{opacity:1}92%{transform:translate(220px,80px) rotate(20deg);opacity:0}100%{opacity:0}}
@keyframes mk-sway{0%{transform:rotate(-14deg)}100%{transform:rotate(14deg)}}
@keyframes rg-sing{0%,100%{transform:rotate(-6deg) translateY(0)}50%{transform:rotate(6deg) translateY(-3px)}}
.act-sing .rg-head{animation:rg-sing .9s ease-in-out infinite}
.act-sing .rg-armR{animation:rg-gest .9s ease-in-out infinite}
.act-sing .rg-armL{animation:rg-upL 1.8s ease-in-out infinite}
@keyframes rg-note{0%{transform:translate(0,0) rotate(-10deg) scale(.5);opacity:0}20%{opacity:1}100%{transform:translate(var(--hx),calc(var(--s)*-.6)) rotate(15deg) scale(1.1);opacity:0}}
.rg-note{position:absolute;top:12%;font:900 20px system-ui,sans-serif;color:#7048E8;text-shadow:0 0 3px #fff,0 0 3px #fff;animation:rg-note 1.8s ease-out infinite}
@keyframes rg-dancebody{0%,100%{transform:rotate(-7deg)}50%{transform:rotate(7deg)}}
.act-dance .rg-body{animation:rg-dancebody .72s ease-in-out infinite}
.act-dance .rg-head{animation:rg-dancebody .72s ease-in-out infinite reverse}
@keyframes rg-surp{0%{transform:translateY(0) scale(1)}25%{transform:translateY(-16%) scale(.95,1.08)}55%{transform:translateY(0) scale(1.06,.94)}75%,100%{transform:translateY(0) scale(1)}}
.act-surprised .mk-pose{animation:rg-surp 1.6s ease-out infinite}
.act-surprised .rg-armL{animation:none;transform:rotate(120deg)}
.act-surprised .rg-armR{animation:none;transform:rotate(-120deg)}
@keyframes rg-tremble{0%,100%{transform:translateX(0)}25%{transform:translateX(-2px)}75%{transform:translateX(2px)}}
.act-scared .mk-pose{animation:rg-tremble .12s linear infinite}
.act-scared .rg-armL{animation:none;transform:rotate(-150deg) translateX(10px)}
.act-scared .rg-armR{animation:none;transform:rotate(150deg) translateX(-10px)}
@keyframes rg-stomp{0%,100%{transform:translateY(0) scale(1)}40%{transform:translateY(-4%) scale(1)}60%{transform:translateY(0) scale(1.05,.95)}}
.act-angry .mk-pose{animation:rg-stomp .5s ease-in infinite}
.act-angry .rg-armL{animation:none;transform:rotate(30deg)}
.act-angry .rg-armR{animation:none;transform:rotate(-30deg)}
.act-angry .rg-head{animation:rg-shake .5s ease-in-out infinite}
@keyframes rg-drive{0%,100%{transform:translateX(-14%) translateY(0)}50%{transform:translateX(14%) translateY(-3%)}}
.act-drive .mk-pose{animation:rg-drive 1.4s ease-in-out infinite}
@keyframes rg-sail{0%,100%{transform:rotate(-7deg) translateY(0)}50%{transform:rotate(7deg) translateY(-4%)}}
.act-sail .mk-pose{animation:rg-sail 2s ease-in-out infinite}
@keyframes rg-fly{0%,100%{transform:translate(-12%,0) rotate(-4deg)}50%{transform:translate(12%,-20%) rotate(4deg)}}
.act-fly .mk-pose{animation:rg-fly 2.4s ease-in-out infinite}
.act-fly .rg-armL{animation:rg-upL .3s ease-in-out infinite}
.act-fly .rg-armR{animation:rg-upR .3s ease-in-out infinite}
@media (prefers-reduced-motion: reduce){.mk-spot,.mk-jump,.mk-puff,.mk-rig *,.mk-gate *,.mk-kb,.mk-cloud,.mk-beam,.mk-beam2,.mk-mote,.mk-flick,.mk-sweep,.mk-open,.mk-breathe,.mk-shadow,.mk *{animation:none!important}}
`;
  if (typeof document !== "undefined" && !document.getElementById("mk-fx")) {
    const st = document.createElement("style"); st.id = "mk-fx"; st.textContent = CSS; document.head.appendChild(st);
  }
  // steady pseudo-random numbers, so a scene looks the same each time it is drawn
  const rng = (seed) => { let s = seed * 9301 + 49297; return () => ((s = (s * 9301 + 49297) % 233280), s / 233280); };
  const hash = (str) => [...String(str)].reduce((n, ch) => (n * 31 + ch.charCodeAt(0)) % 9973, 7);

  // what each place gets; positions are fractions of the scene
  const SUN = (x, y) => [x / 400, y / 600];
  const PLACE = {
    gate: { out: true, sun: SUN(330, 70), clouds: 3, birds: 2, flutter: [[0.2, 0.8], [0.82, 0.86]] },
    garden: { out: true, sun: SUN(330, 70), clouds: 3, birds: 1, flutter: [[0.3, 0.8], [0.7, 0.84]] },
    park: { out: true, sun: SUN(330, 70), clouds: 2, birds: 2, flutter: [[0.25, 0.78]] },
    farm: { out: true, sun: SUN(340, 60), clouds: 2, birds: 2, flutter: [[0.7, 0.82]] },
    beach: { out: true, sun: SUN(330, 70), clouds: 2, birds: 3 },
    zoo: { out: true, sun: SUN(320, 80), clouds: 2, birds: 1, flutter: [[0.2, 0.8]] },
    street: { out: true, clouds: 2, birds: 2 },
    market: { out: true, clouds: 2, birds: 1 },
    station: { out: true, clouds: 2, birds: 1 },
    airport: { out: true, clouds: 3, birds: 1 },
    tokyo: { out: true, clouds: 2, birds: 2, petals: 14 },
    mountain: { out: true, clouds: 3, birds: 2 },
    forest: { out: true, clouds: 1, birds: 1, leaves: 10, flutter: [[0.3, 0.75], [0.75, 0.8]] },
    snow: { out: true, clouds: 2, flakes: 34, still: true },
    winter: { flakes: 28, still: true, dust: 0 },
    space: { stars: 26, still: true },
    underwater: { bubbles: 18, rays: true, still: true },
    hall: { beams: [[0.13, 0.1, 1], [0.87, 0.1, -1]], candles: [[0.335, 0.3], [0.64, 0.3]], dust: 16 },
    throne: { beams: [[0.5, -0.04, 0]], dust: 14, spot: [0.5, 0.52] },
    kitchen: { beams: [[0.5, 0.0, 0]], dust: 12 },
    bedroom: { beams: [[0.78, 0.12, -1]], dust: 12 },
    ballroom: { lights: 3, sparkle: 18, dust: 0 },
    ballroom_c: { lights: 3, sparkle: 18, dust: 0 },
    circus: { lights: 2, sparkle: 14, dust: 0 },
    puppet: { lights: 1, dust: 8 },
    cave: { dust: 16, glow: true },
  };
  const INDOOR = { beams: [[0.5, 0, 0]], dust: 12 };

  // behind the characters: sky life outdoors, light and dust indoors, stars at night
  function Back({ place, night, w, H, ground }) {
    const cfg = PLACE[place] ?? INDOOR;
    const kids = useMemo(() => {
      const R = rng(hash(place) + (night ? 5 : 0)), out = [];
      const px = (x) => x * w, py = (y) => y * H;
      if (night) {
        for (let k = 0; k < 16; k++) { const s = 2 + R() * 3; out.push(el("div", { key: "st" + k, className: "mk", style: { left: px(R()), top: py(R() * 0.45), width: s, height: s, borderRadius: s, background: "#FFF9DB", boxShadow: "0 0 6px 2px #FFF3BF99", animation: `mk-twinkle ${2 + R() * 3}s ease-in-out ${-R() * 4}s infinite` } })); }
        out.push(el("div", { key: "moon", className: "mk mk-beam2", style: { left: px(0.45), top: py(-0.1), width: w * 0.9, height: H * 1.1, background: "linear-gradient(200deg, rgba(190,200,255,.5), rgba(190,200,255,0) 62%)", transform: "skewX(-14deg)", transformOrigin: "50% 0" } }));
        for (let k = 0; k < 7; k++) { const x = R(), y = 0.45 + R() * 0.45, A = () => (R() - 0.5) * 60 + "px"; out.push(el("div", { key: "ff" + k, className: "mk", style: { left: px(x), top: py(y), width: 5, height: 5, borderRadius: 5, background: "#FFF3A0", boxShadow: "0 0 10px 4px #FFE06688", "--ax": A(), "--ay": A(), "--bx": A(), "--by": A(), "--cx": A(), "--cy": A(), animation: `mk-fly ${7 + R() * 6}s ease-in-out ${-R() * 6}s infinite, mk-twinkle ${1.6 + R() * 2}s ease-in-out ${-R() * 2}s infinite` } })); }
        return out;
      }
      // weather and other things that fall or rise
      const fall = (n, kind) => { for (let k = 0; k < n; k++) { const dur = (kind === "flake" ? 7 : 9) + R() * 6, s = kind === "flake" ? 4 + R() * 6 : 9 + R() * 7, col = kind === "flake" ? "#FFFFFF" : kind === "petal" ? (k % 2 ? "#FFC9DE" : "#FFE0EC") : ["#F59F00", "#E8590C", "#94D82D"][k % 3];
        out.push(el("div", { key: kind + k, className: "mk", style: { left: px(R() * 1.1 - 0.05), top: -20, width: s, height: kind === "flake" ? s : s * 0.7, borderRadius: kind === "flake" ? "50%" : "70% 0 70% 0", background: col, boxShadow: kind === "flake" ? "0 0 4px #FFFFFF" : "none", opacity: 0.9, "--dx": (R() - 0.5) * 90 + "px", "--h": H + 40 + "px", "--r": (R() - 0.5) * 720 + "deg", animation: `mk-fall ${dur}s linear ${-R() * dur}s infinite` } })); } };
      if (cfg.flakes) fall(cfg.flakes, "flake");
      if (cfg.leaves) fall(cfg.leaves, "leaf");
      if (cfg.petals) fall(cfg.petals, "petal");
      for (let k = 0; k < (cfg.stars ?? 0); k++) { const s = 2 + R() * 4; out.push(el("div", { key: "sx" + k, className: "mk", style: { left: px(R()), top: py(R() * 0.8), width: s, height: s, borderRadius: s, background: "#FFF9DB", boxShadow: "0 0 8px 3px #FFF3BF88", animation: `mk-twinkle ${1.6 + R() * 3}s ease-in-out ${-R() * 4}s infinite` } })); }
      if (cfg.stars) { const dur = 9; out.push(el("div", { key: "shoot", className: "mk", style: { left: px(0.1), top: py(0.12), width: 70, height: 3, borderRadius: 3, background: "linear-gradient(90deg, rgba(255,255,255,0), #FFFFFF)", animation: `mk-shoot ${dur}s ease-in ${-3}s infinite` } })); }
      for (let k = 0; k < (cfg.bubbles ?? 0); k++) { const s = 5 + R() * 12, dur = 6 + R() * 7; out.push(el("div", { key: "bb" + k, className: "mk", style: { left: px(R()), top: py(0.95), width: s, height: s, borderRadius: s, border: "2px solid rgba(255,255,255,.85)", background: "radial-gradient(circle at 30% 30%, rgba(255,255,255,.9) 10%, rgba(255,255,255,.15) 40%)", "--dx": (R() - 0.5) * 50 + "px", "--h": -(H * (0.6 + R() * 0.4)) + "px", animation: `mk-rise ${dur}s ease-in ${-R() * dur}s infinite` } })); }
      if (cfg.rays) [0.2, 0.5, 0.78].forEach((x, k) => out.push(el("div", { key: "uw" + k, className: "mk mk-beam2", style: { left: px(x) - w * 0.12, top: -10, width: w * 0.24, height: H * 0.9, background: "linear-gradient(180deg, rgba(220,250,255,.6), rgba(220,250,255,0))", clipPath: "polygon(35% 0, 65% 0, 100% 100%, 0 100%)", transform: `skewX(${(k - 1) * 12}deg)`, transformOrigin: "50% 0", animationDelay: -k * 2 + "s" } })));
      for (let k = 0; k < (cfg.lights ?? 0); k++) { const cols = ["rgba(255,230,140,.55)", "rgba(255,170,220,.5)", "rgba(170,210,255,.5)"]; out.push(el("div", { key: "lt" + k, className: "mk", style: { left: px((k + 0.5) / cfg.lights) - w * 0.2, top: -10, width: w * 0.4, height: H * 1.05, background: `linear-gradient(180deg, ${cols[k % 3]}, rgba(255,255,255,0) 90%)`, clipPath: "polygon(42% 0, 58% 0, 100% 100%, 0 100%)", transformOrigin: "50% 0", mixBlendMode: "screen", animation: `mk-sway ${4 + k}s ease-in-out ${-k * 1.3}s infinite alternate` } })); }
      for (let k = 0; k < (cfg.sparkle ?? 0); k++) { const s = 6 + R() * 8; out.push(el("div", { key: "sp" + k, className: "mk", style: { left: px(R()), top: py(R() * 0.75), width: s, height: s, background: ["#FFD43B", "#FFFFFF", "#FF8FC8"][k % 3], clipPath: "polygon(50% 0,62% 38%,100% 50%,62% 62%,50% 100%,38% 62%,0 50%,38% 38%)", animation: `mk-twinkle ${1.4 + R() * 2.4}s ease-in-out ${-R() * 3}s infinite` } })); }
      if (cfg.glow) [0.15, 0.85].forEach((x, k) => { const s = w * 0.5; out.push(el("div", { key: "gl" + k, className: "mk mk-flick", style: { left: px(x) - s / 2, top: py(0.35) - s / 2, width: s, height: s, borderRadius: s, background: "radial-gradient(circle, rgba(255,200,110,.6), rgba(255,170,70,0) 65%)", animationDelay: -k * 0.7 + "s" } })); });
      if (cfg.out) {
        const [sx, sy] = cfg.sun ?? [0, 0], sr = w * 0.5;
        if (cfg.sun) out.push(el("div", { key: "rays", className: "mk", style: { left: px(sx) - sr, top: py(sy) - sr, width: sr * 2, height: sr * 2, borderRadius: sr, background: "repeating-conic-gradient(from 0deg, rgba(255,236,150,.34) 0deg 9deg, rgba(255,236,150,0) 9deg 24deg)", WebkitMaskImage: "radial-gradient(circle, #000 12%, transparent 68%)", maskImage: "radial-gradient(circle, #000 12%, transparent 68%)", animation: "mk-spin 70s linear infinite" } }));
        if (cfg.sun) out.push(el("div", { key: "sung", className: "mk", style: { left: px(sx) - sr * 0.55, top: py(sy) - sr * 0.55, width: sr * 1.1, height: sr * 1.1, borderRadius: sr, background: "radial-gradient(circle, rgba(255,246,190,.95), rgba(255,236,150,.35) 45%, rgba(255,236,150,0) 70%)", animation: "mk-glow 5s ease-in-out infinite" } }));
        for (let k = 0; k < (cfg.clouds ?? 0); k++) {
          const cw = w * (0.3 + R() * 0.22), dur = 46 + R() * 40;
          out.push(el("div", { key: "cl" + k, className: "mk mk-cloud", style: { left: 0, top: py(0.03 + k * 0.085 + R() * 0.03), width: cw, height: cw * 0.42, "--w": w + 20 + "px", animationDuration: dur + "s", animationDelay: -R() * dur + "s", opacity: 0.92 } },
            el("div", { className: "mk", style: { left: "6%", top: "38%", width: "88%", height: "62%", borderRadius: 999, background: "linear-gradient(#FFFFFF,#EEF4FF)" } }),
            el("div", { className: "mk", style: { left: "20%", top: "8%", width: "38%", height: "80%", borderRadius: 999, background: "#FFFFFF" } }),
            el("div", { className: "mk", style: { left: "48%", top: "22%", width: "32%", height: "66%", borderRadius: 999, background: "#FFFFFF" } })));
        }
        for (let k = 0; k < (cfg.birds ?? 0); k++) {
          const dur = 16 + R() * 10;
          out.push(el("div", { key: "bd" + k, className: "mk", style: { left: 0, top: py(0.1 + R() * 0.16), "--w": w + "px", animation: `mk-bird ${dur}s linear ${-R() * dur}s infinite` } },
            el("svg", { width: 22, height: 12, viewBox: "0 0 22 12", style: { animation: "mk-flap .5s ease-in-out infinite", transformOrigin: "50% 80%" } }, el("path", { d: "M1 9 Q6 1 11 8 Q16 1 21 9", fill: "none", stroke: "#4B5876", strokeWidth: 2.2, strokeLinecap: "round" }))));
        }
        (cfg.flutter ?? []).forEach(([x, y], k) => { const A = () => (R() - 0.5) * 70 + "px"; out.push(el("div", { key: "bf" + k, className: "mk", style: { left: px(x), top: py(y), "--ax": A(), "--ay": A(), "--bx": A(), "--by": A(), "--cx": A(), "--cy": A(), animation: `mk-fly ${8 + R() * 5}s ease-in-out ${-R() * 5}s infinite` } },
          el("svg", { width: 18, height: 14, viewBox: "0 0 18 14", style: { animation: "mk-flap .32s ease-in-out infinite" } }, el("ellipse", { cx: 5, cy: 6, rx: 4.5, ry: 5.5, fill: k % 2 ? "#FF8FC8" : "#FFD43B" }), el("ellipse", { cx: 13, cy: 6, rx: 4.5, ry: 5.5, fill: k % 2 ? "#FF8FC8" : "#FFD43B" }), el("rect", { x: 8.2, y: 2, width: 1.6, height: 10, rx: 0.8, fill: "#5C3D2E" })))); });
        for (let k = 0; k < (cfg.still ? 0 : 10); k++) { const s = 3 + R() * 3, dur = 7 + R() * 7; out.push(el("div", { key: "po" + k, className: "mk mk-mote", style: { left: px(R()), top: py(0.55 + R() * 0.4), width: s, height: s, background: "#FFFFFF", boxShadow: "0 0 6px 2px #FFFFFFAA", "--o": 0.8, "--dx": (R() - 0.3) * 80 + "px", "--dy": -(30 + R() * 80) + "px", animationDuration: dur + "s", animationDelay: -R() * dur + "s" } })); }
        return out;
      }
      if (cfg.still || cfg.lights) { for (let k = 0; k < (cfg.dust ?? 0); k++) { const s = 2.5 + R() * 3.5, dur = 8 + R() * 9; out.push(el("div", { key: "mo" + k, className: "mk mk-mote", style: { left: px(R()), top: py(0.12 + R() * 0.75), width: s, height: s, background: "#FFF6D6", boxShadow: "0 0 6px 2px rgba(255,240,190,.75)", "--o": 0.6, "--dx": (R() - 0.5) * 70 + "px", "--dy": -(25 + R() * 70) + "px", animationDuration: dur + "s", animationDelay: -R() * dur + "s" } })); } return out; }
      if (cfg.glow) { for (let k = 0; k < (cfg.dust ?? 0); k++) { const s = 2.5 + R() * 3, dur = 8 + R() * 9; out.push(el("div", { key: "mo" + k, className: "mk mk-mote", style: { left: px(R()), top: py(0.2 + R() * 0.7), width: s, height: s, background: "#FFD8A8", boxShadow: "0 0 6px 2px rgba(255,190,110,.7)", "--o": 0.7, "--dx": (R() - 0.5) * 60 + "px", "--dy": -(25 + R() * 60) + "px", animationDuration: dur + "s", animationDelay: -R() * dur + "s" } })); } return out; }
      (cfg.beams ?? []).forEach(([x, y, lean], k) => {
        const bw = w * 0.34;
        out.push(el("div", { key: "bm" + k, className: "mk mk-beam2", style: { left: px(x) - bw / 2, top: py(y), width: bw, height: H * 0.95, background: "linear-gradient(180deg, rgba(255,244,200,.55), rgba(255,244,200,.16) 55%, rgba(255,244,200,0))", clipPath: "polygon(28% 0, 72% 0, 100% 100%, 0 100%)", transform: `skewX(${lean * -16}deg)`, transformOrigin: "50% 0", animationDelay: -k * 2.3 + "s" } }));
        out.push(el("div", { key: "pool" + k, className: "mk mk-beam", style: { left: px(x + lean * 0.2) - bw * 0.75, top: ground - 6, width: bw * 1.5, height: (H - ground) * 0.7, borderRadius: "50%", background: "radial-gradient(ellipse, rgba(255,246,205,.85), rgba(255,246,205,0) 70%)", animationDelay: -k * 2.3 + "s" } }));
      });
      (cfg.candles ?? []).forEach(([x, y], k) => { const s = w * 0.2; out.push(el("div", { key: "cd" + k, className: "mk mk-flick", style: { left: px(x) - s / 2, top: py(y) - s / 2, width: s, height: s, borderRadius: s, background: "radial-gradient(circle, rgba(255,214,120,.95), rgba(255,180,80,.35) 40%, rgba(255,180,80,0) 70%)", animationDelay: -k * 0.6 + "s" } })); });
      if (cfg.spot) { const s = w * 0.9; out.push(el("div", { key: "spot", className: "mk mk-beam", style: { left: px(cfg.spot[0]) - s / 2, top: py(cfg.spot[1]) - s / 2, width: s, height: s, borderRadius: s, background: "radial-gradient(circle, rgba(255,250,220,.8), rgba(255,250,220,0) 65%)" } })); }
      for (let k = 0; k < (cfg.dust ?? 0); k++) { const s = 2.5 + R() * 3.5, dur = 8 + R() * 9; out.push(el("div", { key: "mo" + k, className: "mk mk-mote", style: { left: px(R()), top: py(0.12 + R() * 0.75), width: s, height: s, background: "#FFF6D6", boxShadow: "0 0 6px 2px rgba(255,240,190,.75)", "--o": 0.45 + R() * 0.45, "--dx": (R() - 0.5) * 70 + "px", "--dy": -(25 + R() * 70) + "px", animationDuration: dur + "s", animationDelay: -R() * dur + "s" } })); }
      return out;
    }, [place, night, w, H, ground]);
    return el("div", { className: "mk-fill", style: { zIndex: 1 } }, kids);
  }

  // in front of everything: shading towards the edges, floor shade, a sweep of light when the place changes,
  // and sparkles where she touches
  function Front({ place, night, w, H, ground }) {
    const ref = useRef(null);
    useEffect(() => {
      if (typeof document === "undefined") return;
      const down = (ev) => {
        const box = ref.current; if (!box) return;
        const b = box.getBoundingClientRect(), x = ev.clientX - b.left, y = ev.clientY - b.top;
        if (x < 0 || y < 0 || x > b.width || y > b.height) return;
        const wrap = document.createElement("div"); wrap.className = "mk"; wrap.style.cssText = `left:${x}px;top:${y}px;width:0;height:0`;
        const ring = document.createElement("div"); ring.style.cssText = "position:absolute;left:-34px;top:-34px;width:68px;height:68px;border-radius:50%;border:4px solid #FFFFFFE6;box-shadow:0 0 12px 2px #FFE8A3AA;animation:mk-ring .55s ease-out both";
        wrap.appendChild(ring);
        const COL = ["#FFD43B", "#FF8FC8", "#FFFFFF", "#9BE7FF", "#FFE8A3"];
        for (let k = 0; k < 10; k++) {
          const p = document.createElement("div"), ang = (k / 10) * Math.PI * 2 + Math.random() * 0.5, dist = 38 + Math.random() * 34, s = 6 + Math.random() * 7;
          p.style.cssText = `position:absolute;left:${-s / 2}px;top:${-s / 2}px;width:${s}px;height:${s}px;background:${COL[k % COL.length]};clip-path:polygon(50% 0,62% 38%,100% 50%,62% 62%,50% 100%,38% 62%,0 50%,38% 38%);--dx:${Math.cos(ang) * dist}px;--dy:${Math.sin(ang) * dist}px;animation:mk-p ${0.5 + Math.random() * 0.25}s cubic-bezier(.2,.7,.3,1) both`;
          wrap.appendChild(p);
        }
        box.appendChild(wrap); setTimeout(() => wrap.remove(), 900);
      };
      document.addEventListener("pointerdown", down, true);
      return () => document.removeEventListener("pointerdown", down, true);
    }, []);
    return el("div", { ref, className: "mk-fill", style: { zIndex: 60, borderRadius: 28 } },
      (PLACE[place] ?? INDOOR).out ? null : el("div", { className: "mk", style: { left: 0, right: 0, top: ground, bottom: 0, background: "linear-gradient(180deg, rgba(70,40,110,.10), rgba(70,40,110,0) 30%, rgba(70,40,110,.10))" } }),
      el("div", { className: "mk-fill", style: { background: night ? "radial-gradient(ellipse at 50% 45%, rgba(20,20,70,0) 45%, rgba(10,10,50,.5) 100%)" : "radial-gradient(ellipse at 50% 42%, rgba(60,30,90,0) 58%, rgba(60,30,90,.16) 100%)" } }),
      night ? null : el("div", { className: "mk-fill", style: { background: "linear-gradient(180deg, rgba(255,240,200,.22), rgba(255,240,200,0) 40%)", mixBlendMode: "soft-light" } }),
      el("div", { key: "sw" + place + night, className: "mk mk-sweep", style: { left: 0, top: "-10%", width: "32%", height: "120%", background: "linear-gradient(90deg, rgba(255,255,255,0), rgba(255,255,255,.75) 50%, rgba(255,255,255,0))" } }));
  }

  // the slow camera drift for the painted background
  const Camera = ({ children }) => el("div", { className: "mk-kb", style: { position: "absolute", left: 0, top: 0 } }, children);
  // a soft shadow on the floor under a character
  const Shadow = ({ size, delay = 0 }) => el("div", { className: "mk mk-shadow", style: { left: size * 0.14, top: size * 0.9, width: size * 0.72, height: size * 0.15, borderRadius: "50%", background: "radial-gradient(ellipse, rgba(50,25,80,.55), rgba(50,25,80,0) 70%)", animationDelay: -delay + "s" } });

  // ---- is the voice speaking right now? (so the right character moves its mouth) ----
  const voices = new Set(), talkSubs = new Set();
  const tellTalk = () => talkSubs.forEach((f) => f(voices.size > 0));
  if (typeof HTMLMediaElement !== "undefined" && !HTMLMediaElement.prototype.__mk) {
    const play = HTMLMediaElement.prototype.play;
    HTMLMediaElement.prototype.__mk = true;
    HTMLMediaElement.prototype.play = function () {
      const a = this;
      if (!a.__mkOn) {
        a.__mkOn = true;
        const off = () => { if (voices.delete(a)) tellTalk(); };
        a.addEventListener("playing", () => { if (!/\/music\//.test(a.currentSrc || a.src || "") && !a.loop) { voices.add(a); tellTalk(); } });
        ["pause", "ended", "emptied", "error"].forEach((ev) => a.addEventListener(ev, off));
      }
      return play.apply(a, arguments);
    };
  }
  const useSpeaking = () => {
    const [on, setOn] = React.useState(voices.size > 0);
    useEffect(() => { talkSubs.add(setOn); return () => void talkSubs.delete(setOn); }, []);
    return on;
  };

  // ---- characters with moving parts ----
  // The drawings are single pictures. Here each one is split into head, body and tail by where its pieces are,
  // and people get two arms, so that heads can turn, mouths can talk, arms can wave and tails can wag.
  const INK = "#3B2A4A";
  const RIG = {
    emma: { neck: 119, arms: [[80, 128], [120, 128]], skin: "#FFDDBF", len: 40 },
    papa: { neck: 122, arms: [[66, 140], [134, 140]], skin: "#FFD9B8", len: 42 },
    mama: { neck: 122, arms: [[66, 140], [134, 140]], skin: "#FFD9B8", len: 42, keepBody: 1 },
    cica: { neck: 128, tail: 1, tailAt: [140, 178] },
    kutya: { neck: 126, tail: 2, tailAt: [138, 170] },
    maci: { neck: 126 },
  };
  const NS = "http://www.w3.org/2000/svg";
  const mk = (tag, attrs) => { const n = document.createElementNS(NS, tag); for (const k in attrs) n.setAttribute(k, attrs[k]); return n; };
  function split(svg, id) {
    const cfg = RIG[id]; if (!cfg || svg.__done) return; svg.__done = true;
    const kids = Array.from(svg.children).filter((n) => n.tagName !== "defs");
    const head = mk("g", { class: "rg-head" }), body = mk("g", { class: "rg-body" }), tail = mk("g", { class: "rg-tail" });
    let sleeve = null, big = 0;
    kids.forEach((n, k) => {
      if (k < (cfg.tail ?? 0)) return void tail.appendChild(n);
      let b; try { b = n.getBBox(); } catch (err) { b = { y: 200, height: 0, width: 0 }; }
      const cy = b.y + b.height / 2;
      if (cy < cfg.neck && !(cfg.keepBody && k < cfg.keepBody)) head.appendChild(n);
      else { body.appendChild(n); const f = n.getAttribute("fill"); if (f && f !== "none" && b.width * b.height > big && b.y > 100) { big = b.width * b.height; sleeve = f; } }
    });
    if (cfg.tailAt) tail.style.transformOrigin = cfg.tailAt[0] + "px " + cfg.tailAt[1] + "px";
    svg.appendChild(tail); svg.appendChild(body);
    (cfg.arms ?? []).forEach(([x, y], k) => {
      const dir = k ? 1 : -1, x2 = x + dir * 9, y2 = y + cfg.len;
      const arm = mk("g", { class: k ? "rg-armR" : "rg-armL" });
      arm.style.transformOrigin = x + "px " + y + "px";
      arm.appendChild(mk("path", { d: `M${x} ${y} L${x2} ${y2}`, stroke: INK, "stroke-width": 17, "stroke-linecap": "round" }));
      arm.appendChild(mk("path", { d: `M${x} ${y} L${x2} ${y2}`, stroke: sleeve || "#8FD3FF", "stroke-width": 11.5, "stroke-linecap": "round" }));
      arm.appendChild(mk("circle", { cx: x2 + dir, cy: y2 + 3, r: 8, fill: cfg.skin, stroke: INK, "stroke-width": 3 }));
      svg.appendChild(arm);
    });
    svg.appendChild(head);
  }
  const HEART = `<svg viewBox="0 0 20 20" width="100%" height="100%"><path d="M10 17 L2.5 9.5 a4.4 4.4 0 0 1 7.5 -4 a4.4 4.4 0 0 1 7.5 4 z" fill="#FF6B9D" stroke="#C2255C" stroke-width="1.5" stroke-linejoin="round"/></svg>`;

  function Actor({ id, size, act = "idle", mood = "idle", kick = 0, xml, speaker, said, x = 0.5, sceneW = 0, noWalk, over }) {
    const box = useRef(null), walker = useRef(null);
    const speaking = useSpeaking();
    const talking = !!speaker && speaking;
    const canBlink = mood === "idle" || mood === "sad" || mood === "eat";
    const html = useMemo(() => ({ base: xml(mood), blink: canBlink ? xml("blink") : null, talk: xml(mood === "happy" ? "idle" : "eat") }), [id, mood, xml(mood)]);
    // split each drawing into its moving parts once it is on the page
    useEffect(() => { const b = box.current; if (b) b.querySelectorAll(".ly > svg").forEach((s) => split(s, id)); }, [html]);
    // blink now and then; move the mouth while this character is the one speaking
    useEffect(() => {
      const b = box.current; if (!b) return;
      const L = (n) => b.querySelector(".ly." + n), show = (n) => ["base", "blink", "talk"].forEach((k) => { const l = L(k); if (l) l.classList.toggle("off", k !== n); });
      show("base");
      if (talking) { let open = false; const t = setInterval(() => { open = !open; show(open ? "talk" : "base"); }, 150); return () => (clearInterval(t), show("base")); }
      if (!canBlink) return;
      let t; const loop = () => { t = setTimeout(() => { show("blink"); t = setTimeout(() => (show("base"), loop()), 150); }, 1800 + Math.random() * 3000); };
      loop(); return () => clearTimeout(t);
    }, [talking, html]);
    // a "no" shakes the head, a "yes" nods
    const gesture = speaker && said ? (/(^|[\s?!.,])(nem|nincs)([\s?!.,]|$)/i.test(said) ? "g-shake" : /^(igen|jó|persze)([\s?!.,]|$)/i.test(said) ? "g-nod" : "") : "";
    // walk in from the nearer side when first seen, and waddle whenever she moves to a new spot
    const lastX = useRef(null);
    useEffect(() => {
      const wk = walker.current, b = box.current; if (!wk || !b || !wk.animate) return;
      const first = lastX.current === null, moved = !first && Math.abs(lastX.current - x) > 0.02; lastX.current = x;
      if (noWalk || (!first && !moved)) return;
      b.classList.add("walk");
      let dur = 560;
      if (first && sceneW) { const from = x < 0.5 ? -(x * sceneW + size) : (1 - x) * sceneW + size; dur = 650 + Math.abs(from) * 1.6; wk.animate([{ transform: `translateX(${from}px)` }, { transform: "translateX(0)" }], { duration: dur, easing: "cubic-bezier(.25,.6,.3,1)", delay: 380 + x * 300, fill: "backwards" }); dur += 380 + x * 300; }
      const t = setTimeout(() => b.classList.remove("walk"), dur);
      return () => (clearTimeout(t), b.classList.remove("walk"));
    }, [x]);
    // a little jump when she is touched
    useEffect(() => { const wk = walker.current; if (kick && wk && wk.animate) wk.animate([{ transform: "translateY(0) scale(1,1)" }, { transform: `translateY(${-size * 0.2}px) scale(.95,1.07)`, offset: 0.4 }, { transform: "translateY(0) scale(1.07,.93)", offset: 0.8 }, { transform: "translateY(0) scale(1,1)" }], { duration: 480, easing: "ease-out" }); }, [kick]);
    const layer = (name, h) => (h ? el("div", { key: name, className: "ly " + name + (name === "base" ? "" : " off"), dangerouslySetInnerHTML: { __html: h } }) : null);
    return el("div", { ref: walker, style: { position: "relative", width: size, height: size, opacity: act === "gone" ? 0 : 1 } },
      el("div", { ref: box, className: "mk-rig act-" + act + (talking ? " talk" : "") + (gesture ? " " + gesture : "") + (id === "kutya" ? " fast" : ""), style: { width: size, height: size, "--s": size + "px" } },
        el("div", { className: "mk-pose" }, layer("base", html.base), layer("blink", html.blink), layer("talk", html.talk)),
        act === "sad" ? [el("div", { key: "t1", className: "rg-tear", style: { left: "30%", top: "46%" } }), el("div", { key: "t2", className: "rg-tear", style: { left: "63%", top: "46%", animationDelay: "-.75s" } })] : null,
        act === "sleep" ? [0, 1, 2].map((k) => el("div", { key: "z" + k, className: "rg-z", style: { animationDelay: -k * 0.9 + "s" } }, "z")) : null,
        act === "happy" || act === "drink" || act === "eat" ? [0, 1, 2].map((k) => el("div", { key: "h" + k, className: "rg-heart", style: { left: 20 + k * 26 + "%", "--hx": (k - 1) * 14 + "px", animationDelay: -k * 0.55 + "s" }, dangerouslySetInnerHTML: { __html: HEART } })) : null,
        act === "sing" || act === "dance" ? [0, 1, 2].map((k) => el("div", { key: "n" + k, className: "rg-note", style: { left: 18 + k * 28 + "%", "--hx": (k - 1) * 16 + "px", animationDelay: -k * 0.6 + "s" } }, k % 2 ? "\u266B" : "\u266A")) : null),
      over ?? null);
  }

  // everything in the scene sits on this stage, so the camera can push in and each new place can arrive smoothly
  function Stage({ place, night, children }) {
    const ref = useRef(null), first = useRef(true), zoom = useRef(null);
    useEffect(() => {
      const push = (ev) => { const n = ref.current; if (!n || !n.animate) return; const b = n.getBoundingClientRect(); n.style.transformOrigin = `${ev.detail.x - b.left}px ${ev.detail.y - b.top}px`; zoom.current = n.animate([{ transform: "scale(1)" }, { transform: "scale(2.7)" }], { duration: 950, delay: 250, easing: "cubic-bezier(.45,0,.7,.5)", fill: "forwards" }); };
      window.addEventListener("mk-push", push); return () => window.removeEventListener("mk-push", push);
    }, []);
    useEffect(() => {
      const n = ref.current; if (!n || !n.animate) return;
      if (zoom.current) { zoom.current.cancel(); zoom.current = null; }
      if (first.current) return void (first.current = false);
      n.style.transformOrigin = "50% 60%";
      n.animate([{ transform: "scale(1.28)", opacity: 0.15 }, { transform: "scale(1)", opacity: 1 }], { duration: 700, easing: "cubic-bezier(.2,.8,.3,1)" });
    }, [place, night]);
    return el("div", { ref, style: { position: "absolute", left: 0, top: 0, right: 0, bottom: 0 } }, children);
  }

  // the castle: flags flutter, and when she touches it the doors swing open and the camera goes in
  function Gate({ size }) {
    const ref = useRef(null);
    const st = `stroke="${INK}" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round"`;
    const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200"><rect x="40" y="70" width="120" height="110" fill="#E6E1F2" ${st}/><rect x="20" y="50" width="40" height="130" fill="#D6CFEA" ${st}/><rect x="140" y="50" width="40" height="130" fill="#D6CFEA" ${st}/><path d="M14 52 l26 -36 l26 36 z M134 52 l26 -36 l26 36 z" fill="#9B6BDF" ${st}/><path d="M60 70 v-14 h14 v14 M93 70 v-14 h14 v14 M126 70 v-14 h14 v14" fill="#E6E1F2" ${st}/>` +
      `<rect x="30" y="86" width="14" height="22" rx="7" fill="#7FB8E6" ${st}/><rect x="156" y="86" width="14" height="22" rx="7" fill="#7FB8E6" ${st}/>` +
      `<path d="M78 180 v-50 q22 -30 44 0 v50 z" fill="#5B3A1E" ${st}/><g class="in"><path d="M80 180 v-49 q20 -27 40 0 v49 z" fill="#FFE8A3"/><path d="M88 180 v-40 q12 -16 24 0 v40 z" fill="#FFF9DB"/></g>` +
      `<g class="dl"><path d="M78 180 v-50 q10 -14 22 -15 v65 z" fill="#B9773F" ${st}/><circle cx="94" cy="156" r="2.6" fill="#FFD43B" stroke="${INK}" stroke-width="1.5"/></g><g class="dr"><path d="M122 180 v-50 q-10 -14 -22 -15 v65 z" fill="#B9773F" ${st}/><circle cx="106" cy="156" r="2.6" fill="#FFD43B" stroke="${INK}" stroke-width="1.5"/></g>` +
      `<path d="M40 16 v-14" ${st}/><path d="M160 16 v-14" ${st}/><g class="fl" style="transform-origin:40px 8px"><path d="M40 2 l16 6 l-16 6 z" fill="#E8546B" ${st}/></g><g class="fl" style="transform-origin:160px 8px"><path d="M160 2 l16 6 l-16 6 z" fill="#E8546B" ${st}/></g></svg>`;
    const open = (ev) => { const n = ref.current; if (!n || n.classList.contains("open")) return; n.classList.add("open"); const b = n.getBoundingClientRect(); window.dispatchEvent(new CustomEvent("mk-push", { detail: { x: b.left + b.width / 2, y: b.top + b.height * 0.8 } })); };
    return el("div", { ref, className: "mk-gate", onPointerDown: open, style: { width: size, height: size, filter: "drop-shadow(0 6px 5px rgba(60,30,90,.22))" }, dangerouslySetInnerHTML: { __html: svg } });
  }


  // hiding places: they rustle now and then, and shake when touched
  function Spot({ delay = 0, children }) {
    const ref = useRef(null);
    const shake = () => { const n = ref.current; if (n && n.animate) n.animate([{ transform: "rotate(0)" }, { transform: "rotate(-10deg) scale(1.06,.94)" }, { transform: "rotate(9deg)" }, { transform: "rotate(-6deg)" }, { transform: "rotate(3deg)" }, { transform: "rotate(0)" }], { duration: 520, easing: "ease-out" }); };
    return el("div", { ref, className: "mk-spot", onPointerDown: shake, style: { animationDelay: -(delay * 1.37) + "s" } }, children);
  }
  // someone found: jumps up out of the hiding place in a puff of dust
  function JumpOut({ size, children }) {
    const puffs = useMemo(() => Array.from({ length: 9 }, (_, k) => { const a = Math.PI * (1.05 + (k / 8) * 0.9), d = size * (0.35 + Math.random() * 0.25), s = size * (0.14 + Math.random() * 0.1); return { k, s, dx: Math.cos(a) * d + "px", dy: Math.sin(a) * d * 0.7 + "px", c: k % 3 ? "#FFFFFF" : "#FFE8A3" }; }), [size]);
    return el("div", { style: { position: "relative", width: size, height: size } },
      puffs.map((p) => el("div", { key: p.k, className: "mk-puff", style: { left: size / 2 - p.s / 2, top: size * 0.95 - p.s / 2, width: p.s, height: p.s, background: p.c, boxShadow: "0 0 6px rgba(255,255,255,.8)", "--dx": p.dx, "--dy": p.dy, } })),
      el("div", { className: "mk-jump" }, children));
  }
  e.Spot = Spot; e.JumpOut = JumpOut;
  e.Back = Back; e.Front = Front; e.Camera = Camera; e.Shadow = Shadow; e.Actor = Actor; e.Stage = Stage; e.Gate = Gate;
  e.on = () => true;
}, 7005, [89]);
