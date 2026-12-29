/**
 * Candice 02 — "3 icônes mode de série". Every scene has its own staging idea, drawn from the sentence it
 * illustrates (see edit/candice02.tsx). Shared language only: Instrument Serif, expo-out easing, directional
 * motion blur, colours sampled from her room (linen, blue sweater, dark wood, orange notebook).
 * All `at` are SOURCE seconds.
 */
import React from "react";
import { AbsoluteFill, Easing, Img, interpolate, interpolateColors, random, staticFile, useCurrentFrame } from "remotion";
import { clamp } from "../lib/anim";
import { useAt } from "../edit/clock";
import { MBlur, expo, p01, smooth } from "./Scenes";

export const P = { linen: "#D8C9AE", blue: "#A9C6C8", wood: "#3B2A20", orange: "#E0472B", cream: "#F4EFE6", ink: "#1C1613" };
const A = (n: string) => staticFile(`img/candice/c02/${n}`);
const SH = "drop-shadow(0 34px 38px rgba(30,18,8,.34)) drop-shadow(0 6px 9px rgba(30,18,8,.22))";
const soft = Easing.bezier(0.33, 0, 0.2, 1);

const useT = () => {
  const at = useAt();
  const f = useCurrentFrame();
  return { f, at, k: (s: number, d = 16, e = expo) => p01(f, at(s) - 2, at(s) - 2 + d, e) };
};

type TxtP = { at: number; out?: number; x: number; y: number; size: number; color?: string; it?: boolean; align?: "left" | "center" | "right"; ls?: string; stagger?: number; style?: React.CSSProperties; children: string };
/** Serif line whose letters rise one after the other out of a mask. */
export const T: React.FC<TxtP> = ({ at: s, out, x, y, size, color = P.cream, it, align = "left", ls = "-0.02em", stagger = 0.7, style, children }) => {
  const { f, at } = useT();
  const a = at(s) - 2;
  const o = out === undefined ? 0 : p01(f, at(out) - 6, at(out) + 3, smooth);
  if (f < a - 1 || o >= 1) return null;
  const words = children.split(" ");
  let n = 0;
  return (
    <div style={{ position: "absolute", left: x, top: y, translate: `${align === "left" ? 0 : align === "center" ? -50 : -100}% 0`, whiteSpace: "nowrap", fontFamily: "InstrumentSerif", fontStyle: it ? "italic" : "normal", fontSize: size, letterSpacing: ls, lineHeight: 1.12, color, ...style }}>
      {words.map((w, i) => (
        <span key={i} style={{ display: "inline-block", overflow: "hidden", padding: "0 0.09em 0.06em", margin: "0 -0.09em", marginRight: i < words.length - 1 ? "0.13em" : "-0.09em" }}>
          {[...w].map((c, j) => {
            const p = p01(f, a + n * stagger, a + n * stagger + 15);
            n++;
            return <span key={j} style={{ display: "inline-block", translate: `0 ${(1 - p) * 112 - o * 112}%`, rotate: `${(1 - p) * 5}deg` }}>{c}</span>;
          })}
        </span>
      ))}
    </div>
  );
};

/** Matted Candice, back on top of whatever sits "behind" her. Frame index = source frame. */
const Her: React.FC<{ from: number; to: number }> = ({ from, to }) => {
  const { f, at } = useT();
  const src = Math.round(f - at(0));
  if (src < Math.round(from * 30) || src >= Math.round(to * 30)) return null;
  return <Img src={A(`matte/${String(src).padStart(5, "0")}.webp`)} style={{ position: "absolute", inset: 0, width: 1080, height: 1920 }} />;
};

const Cut: React.FC<{ src: string; x: number; y: number; w: number; dx?: number; dy?: number; vx?: number; vy?: number; id: string; rot?: number; o?: number; filter?: string; shadow?: string; scale?: number; z?: number; origin?: string }> = ({ src, x, y, w, dx = 0, dy = 0, vx = 0, vy = 0, id, rot = 0, o = 1, filter = "", shadow = SH, scale = 1, z, origin }) => (
  <MBlur id={id} vx={vx} vy={vy} style={{ position: "absolute", left: x, top: y, width: w, translate: `${dx}px ${dy}px`, rotate: `${rot}deg`, scale: String(scale), opacity: o, zIndex: z, transformOrigin: origin }}>
    <Img src={A(src)} style={{ width: "100%", display: "block", filter: `${filter} ${shadow}` }} />
  </MBlur>
);

/** Expo travel from an offset, with its velocity (for the motion blur). */
const travel = (f: number, a: number, d: number, from: number, e = expo) => {
  const v = (x: number) => from * (1 - p01(x, a, a + d, e));
  return { d: v(f), v: v(f) - v(f - 1) };
};

/* ============ 1 · hook — the three men rise behind her shoulders ============ */
export const HookTrio: React.FC = () => {
  const { f, at } = useT();
  const it = [
    { src: "p_carmy.png", x: 145, y: -45, w: 770, s: 0.3, fy: 900, fx: 0, r: 0 },
    { src: "p_eddie.png", x: -170, y: 300, w: 720, s: 0.02, fy: 300, fx: -700, r: -3 },
    { src: "p_kendall.png", x: 505, y: 235, w: 640, s: 0.16, fy: 300, fx: 700, r: 3, fl: "brightness(1.45) contrast(.94)" },
  ];
  const breathe = interpolate(f, [0, 70], [0, 1], clamp);
  return (
    <>
      <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(40,26,14,.42), rgba(40,26,14,0) 55%)", opacity: p01(f, 0, 12) }} />
      {it.map((o, i) => {
        const X = travel(f, at(o.s), 20, o.fx);
        const Y = travel(f, at(o.s), 20, o.fy);
        return f < at(o.s) ? null : <Cut key={i} id={`hk${i}`} src={o.src} x={o.x} y={o.y} w={o.w} dx={X.d} dy={Y.d - breathe * (10 + i * 5)} vx={X.v} vy={Y.v} rot={o.r * (1 - p01(f, at(o.s), at(o.s) + 26))} filter={o.fl} />;
      })}
      <Her from={0} to={2.3} />
    </>
  );
};

/* ============ 2 · Eddie — name as a stage set, he steps in front of it ============ */
export const EddieIntro: React.FC = () => {
  const { f, at } = useT();
  const Y = travel(f, at(2.02), 24, 700);
  const push = interpolate(f, [0, 48], [0, 1], clamp);
  return (
    <AbsoluteFill style={{ overflow: "hidden", background: "#2A1512" }}>
      <Img src={A("s_eddie_fauteuil.jpg")} style={{ position: "absolute", height: 2300, left: -1900 - push * 60, top: -150, filter: "blur(16px) brightness(.72) saturate(1.05)" }} />
      <T at={1.98} x={540} y={300} size={560} align="center" stagger={1.4} color={P.cream}>Eddie</T>
      <Cut id="ed" src="p_eddie.png" x={-60} y={790} w={1200} dy={Y.d - push * 24} vy={Y.v} scale={1 + push * 0.025} origin="50% 100%" />
      <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(20,8,6,0) 68%, rgba(20,8,6,.82) 100%)" }} />
      <T at={2.4} x={540} y={1590} size={120} it align="center">The Gentlemen</T>
    </AbsoluteFill>
  );
};

/* ============ 3 · "on ne cesse d'en entendre parler" — his name keeps running on her wall ============ */
export const NameWall: React.FC = () => {
  const { f, at } = useT();
  const o = p01(f, at(3.45), at(3.45) + 14, smooth);
  return (
    <>
      <div style={{ position: "absolute", inset: 0, opacity: o, WebkitMaskImage: "linear-gradient(180deg,#000 60%,transparent 88%)" }}>
        {[0, 1, 2, 3, 4].map((r) => (
          <div key={r} style={{ position: "absolute", top: 30 + r * 178, left: -500, whiteSpace: "nowrap", fontFamily: "InstrumentSerif", fontStyle: r % 2 ? "italic" : "normal", fontSize: 196, lineHeight: 1, letterSpacing: "-0.02em", color: "#FFF6E4", opacity: 0.92, translate: `${(r % 2 ? 1 : -1) * (f * 5.2 + (1 - o) * 220)}px 0` }}>
            {"Eddie Eddie Eddie Eddie Eddie Eddie Eddie"}
          </div>
        ))}
      </div>
      <Her from={3.2} to={5.2} />
    </>
  );
};

/* ============ 4 · "discret, chic, marquant" — type grows with the adjective ============ */
export const ChicPhoto: React.FC = () => {
  const { f, at } = useT();
  const m = p01(f, at(7.28), at(7.28) + 30, soft);
  const z = interpolate(f, [0, 102], [1.14, 1], clamp) + 0.09 * m;
  return (
    <AbsoluteFill style={{ overflow: "hidden", background: "#160B08" }}>
      <Img src={A("s_eddie_costume.jpg")} style={{ position: "absolute", height: 1920, left: -1560, top: 0, transformOrigin: "62% 35%", scale: String(z), filter: "brightness(1.08)" }} />
      <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(16,8,6,0) 45%, rgba(16,8,6,.86) 88%)" }} />
      <T at={4.95} out={6.02} x={540} y={1300} size={60} align="center" stagger={0.3}>Son style à la fois</T>
      <T at={5.6} out={6.02} x={540} y={1390} size={84} align="center" ls="0.02em" stagger={0.5} style={{ opacity: 0.85 }}>discret,</T>
      <T at={6.1} out={7.1} x={540} y={1210} size={390} it align="center" stagger={1.4}>chic</T>
      <T at={6.72} out={7.1} x={540} y={1610} size={60} align="center" stagger={0.3}>et en même temps</T>
      <T at={7.26} x={540} y={1240} size={76} align="center" stagger={0.4}>particulièrement</T>
      <T at={7.72} x={540} y={1320} size={296} align="center" stagger={0.8} ls="-0.04em">marquant.</T>
    </AbsoluteFill>
  );
};

/* ============ 5 · the wardrobe turns — one garment per word ============ */
export const Wardrobe: React.FC = () => {
  const { f, at } = useT();
  const g = [
    { src: "tweed_suit.png", h: 1060, s: 8.5, a: "costumes", b: "britanniques", bg: "#D9CBB2" },
    { src: "waxed.png", h: 900, s: 9.66, a: "vestes", b: "cirées", bg: "#A8B0A4" },
    { src: "knit_blue.png", h: 860, s: 10.7, a: "mailles", b: "torsadées", bg: "#A9C6C8" },
    { src: "loafers.png", h: 560, s: 11.34, a: "mocassins", b: "en daim", bg: "#C9A98A" },
  ];
  const stops = g.map((q) => at(q.s));
  const pos = (x: number) => g.slice(1).reduce((acc, _, i) => acc + p01(x, stops[i + 1] - 7, stops[i + 1] + 12, Easing.bezier(0.6, 0, 0.1, 1)), p01(x, -10, 14) - 1);
  const r = pos(f), v = r - pos(f - 1);
  const bg = interpolateColors(Math.max(0, r), [0, 1, 2, 3], g.map((q) => q.bg));
  return (
    <AbsoluteFill style={{ background: bg, overflow: "hidden" }}>
      <AbsoluteFill style={{ background: "radial-gradient(70% 46% at 50% 48%, rgba(255,255,255,.42), rgba(255,255,255,0))" }} />
      {g.map((q, i) => <T key={q.a} at={q.s + (i ? 0.02 : 0.1)} out={g[i + 1]?.s} x={540} y={170} size={i === 3 ? 262 : 300} align="center" color={P.ink} stagger={0.6}>{q.a}</T>)}
      {g.map((q, i) => {
        const th = (i - r) * (Math.PI / 2);
        const c = Math.cos(th), s = Math.sin(th);
        const near = (c + 1) / 2;
        const turn = Math.sin((f - stops[i]) / 17) * 9 * near + (i - r) * -38;
        return (
          <div key={q.src} style={{ position: "absolute", left: 540, top: 985, zIndex: Math.round(near * 100), translate: "-50% -50%", perspective: 1500 }}>
            <div style={{ transform: `translateX(${s * 660}px) scale(${0.34 + 0.66 * near}) rotateY(${turn}deg)`, opacity: interpolate(near, [0.02, 0.4], [0.0, 1], clamp), filter: `blur(${(1 - near) * 7 + Math.abs(v) * 34 * near}px)` }}>
              <Img src={A(q.src)} style={{ height: q.h, display: "block", filter: SH }} />
            </div>
          </div>
        );
      })}
      <div style={{ position: "absolute", left: 540, top: 1560, width: 560, height: 40, translate: "-50% 0", borderRadius: "50%", background: "rgba(30,18,8,.26)", filter: "blur(22px)" }} />
      {g.map((q, i) => <T key={q.b} at={q.s + 0.24} out={g[i + 1]?.s} x={540} y={1620} size={118} it align="center" color={P.ink} stagger={0.5}>{q.b}</T>)}
    </AbsoluteFill>
  );
};

/* ============ 6 · "l'apogée du style anglais" — the estate opens like a landscape ============ */
export const Apogee: React.FC = () => {
  const { f, at } = useT();
  const o = p01(f, at(13.0), at(13.0) + 26, Easing.bezier(0.7, 0, 0.1, 1));
  const pan = interpolate(f, [0, 70], [0, 1], clamp);
  return (
    <AbsoluteFill style={{ background: "#26383A", overflow: "hidden" }}>
      <div style={{ position: "absolute", left: 0, right: 0, top: 520, height: 860, clipPath: `inset(${(1 - o) * 49.7}% 0 ${(1 - o) * 49.7}% 0)` }}>
        <Img src={A("s_eddie_ciree.jpg")} style={{ position: "absolute", height: 860, left: -296 + 90 * (1 - pan), top: 0, scale: String(1.1 - 0.06 * pan) }} />
      </div>
      <T at={13.08} x={540} y={215} size={330} align="center" stagger={1.1}>{"l’apogée"}</T>
      <T at={13.78} x={540} y={1420} size={176} it align="center">du style anglais</T>
    </AbsoluteFill>
  );
};

/* ============ 7 · "casual, décontracté" — two prints pinned on the wall behind her ============ */
export const Prints: React.FC = () => {
  const { f, at } = useT();
  const pr = [
    { src: "s_eddie_marche.jpg", s: 16.35, x: 40, y: 70, w: 620, h: 465, r: -4, fx: -900 },
    { src: "s_eddie_foret.jpg", s: 16.95, x: 500, y: 190, w: 560, h: 400, r: 3.5, fx: 900 },
  ];
  return (
    <>
      {pr.map((p, i) => {
        const X = travel(f, at(p.s), 22, p.fx);
        if (f < at(p.s)) return null;
        return (
          <MBlur key={i} id={`pr${i}`} vx={X.v} vy={0} style={{ position: "absolute", left: p.x, top: p.y, translate: `${X.d}px 0`, rotate: `${p.r + X.d * 0.012 + Math.sin(f / 26 + i) * 0.5}deg` }}>
            <div style={{ padding: "18px 18px 58px", background: "#FBF8F1", boxShadow: "0 26px 50px rgba(40,24,10,.38)" }}>
              <div style={{ width: p.w, height: p.h, overflow: "hidden" }}><Img src={A(p.src)} style={{ width: "100%", height: "100%", objectFit: "cover", objectPosition: i ? "50% 20%" : "35% 40%", scale: "1.08" }} /></div>
            </div>
          </MBlur>
        );
      })}
      <Her from={15.8} to={18.8} />
    </>
  );
};

/* ============ 8 · "aristocrate arrogant" — magazine cover; the title gets bigger than him ============ */
export const Cover: React.FC = () => {
  const { f, at } = useT();
  const o = p01(f, -2, 24);
  const g = p01(f, at(20.36), at(20.36) + 22);
  const d = interpolate(f, [0, 80], [0, 1], clamp);
  return (
    <AbsoluteFill style={{ background: "#4B1719", overflow: "hidden" }}>
      <div style={{ position: "absolute", left: 90, top: 200, width: 900, height: 1240, overflow: "hidden", clipPath: `inset(${(1 - o) * 100}% 0 0 0)` }}>
        <Img src={A("s_eddie_fauteuil.jpg")} style={{ position: "absolute", height: 1240, left: -400, top: 0, scale: String(1.22 - 0.14 * o - 0.05 * d + 0.1 * g), transformOrigin: "42% 30%" }} />
        <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(40,10,10,0) 55%, rgba(50,12,14,.75) 100%)" }} />
      </div>
      <T at={18.8} x={90} y={96} size={70} stagger={0.4}>Il a vraiment son petit côté</T>
      <T at={19.55} x={540} y={1160} size={258} align="center" stagger={0.8} ls="-0.035em">aristocrate</T>
      <T at={20.36} x={540} y={1410} size={290} it align="center" stagger={1} ls="-0.03em">arrogant</T>
    </AbsoluteFill>
  );
};

/* ============ 9 · "les vêtements font tout" — his clothes orbit behind her head ============ */
export const OrbitBehind: React.FC = () => {
  const { f, at } = useT();
  const g = [["tweed_suit.png", 330], ["knit_cream.png", 350], ["loafers.png", 340], ["waxed2.png", 330], ["check_coat.png", 320]] as const;
  const a0 = at(22.85);
  const t = f - a0;
  const o = p01(f, a0, a0 + 24) * (1 - p01(f, at(24.72), at(24.72) + 5, smooth));
  return (
    <>
      {t < 0 ? null : g.map(([src, w], i) => {
        const th = (i / g.length) * Math.PI * 2 + t / 24 - (1 - p01(f, a0, a0 + 24)) * 1.6;
        const x = 520 + Math.cos(th) * 470 * o, y = 560 + Math.sin(th) * 400 * o;
        return <div key={src} style={{ position: "absolute", left: x, top: y, width: w, translate: "-50% -50%", scale: String(0.25 + 0.75 * o), opacity: Math.min(1, o * 2.5), rotate: `${Math.sin(th) * 9}deg` }}><Img src={A(src)} style={{ width: "100%", filter: SH }} /></div>;
      })}
      <Her from={22.4} to={24.83} />
    </>
  );
};

/* ============ 10 · "sa colorimétrie" — colours lifted from his outfit unroll as bolts of cloth ============ */
export const Colorimetry: React.FC = () => {
  const { f, at } = useT();
  const cols = ["#5A4532", "#7F9BA1", "#A5572F", "#B98B49", "#2E2520"];
  const Y = travel(f, at(27.0), 24, 500);
  return (
    <AbsoluteFill style={{ background: "#EDE4D3", overflow: "hidden" }}>
      {cols.map((c, i) => {
        const p = p01(f, at(27.75) + i * 4, at(27.75) + i * 4 + 26, Easing.bezier(0.22, 1, 0.3, 1));
        return (
          <div key={c} style={{ position: "absolute", left: i * 216, top: 0, width: 217, height: `${p * 100}%`, background: `linear-gradient(90deg, rgba(0,0,0,.16), rgba(255,255,255,.08) 22%, rgba(0,0,0,0) 60%, rgba(0,0,0,.14)), ${c}` }}>
            <div style={{ position: "absolute", bottom: 0, left: 0, right: 0, height: 26, background: "linear-gradient(180deg, rgba(255,255,255,.18), rgba(0,0,0,.28))" }} />
          </div>
        );
      })}
      <Cut id="colo" src="p_eddie.png" x={-90} y={690} w={1260} dy={Y.d} vy={Y.v} scale={1 + f * 0.0005} origin="50% 100%" />
      <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(20,10,6,0) 72%, rgba(20,10,6,.6) 100%)" }} />
      <T at={27.0} out={27.95} x={540} y={300} size={92} align="center" color={P.ink} stagger={0.4}>et deux, il respecte</T>
      <T at={28.22} x={540} y={215} size={100} align="center" stagger={0.5}>parfaitement sa</T>
      <T at={28.76} x={540} y={325} size={208} it align="center" stagger={0.8}>colorimétrie.</T>
    </AbsoluteFill>
  );
};

/* ============ 11 · Carmy — kitchen doors: two panels swing open on him ============ */
export const CarmyIntro: React.FC = () => {
  const { f, at } = useT();
  const o = p01(f, 0, 26, Easing.bezier(0.7, 0, 0.12, 1));
  return (
    <AbsoluteFill style={{ background: P.cream, overflow: "hidden", perspective: 1800 }}>
      <Img src={A("s_carmy_cuisine.jpg")} style={{ position: "absolute", height: 1500, left: -1010, top: 0, scale: String(1.16 - 0.1 * o - f * 0.0006), transformOrigin: "72% 25%" }} />
      <AbsoluteFill style={{ background: `linear-gradient(180deg, rgba(27,46,82,0) 50%, #1B2E52 78%)` }} />
      <T at={29.72} x={540} y={1255} size={405} align="center" stagger={1.4}>Carmy</T>
      <T at={30.05} x={540} y={1665} size={110} it align="center">dans The Bear</T>
      {[0, 1].map((s) => (
        <div key={s} style={{ position: "absolute", top: 0, left: s * 540, width: 541, height: 1920, background: "linear-gradient(90deg,#C6CCCD,#E3E6E5 45%,#B9C0C2)", transformOrigin: s ? "100% 50%" : "0% 50%", transform: `rotateY(${(s ? 1 : -1) * o * 100}deg)`, opacity: o > 0.98 ? 0 : 1 }}>
          <div style={{ position: "absolute", top: 520, left: s ? 90 : 251, width: 200, height: 420, borderRadius: 100, background: "linear-gradient(160deg,#26343C,#5F7178)", boxShadow: "inset 0 0 0 10px #9AA3A6" }} />
        </div>
      ))}
    </AbsoluteFill>
  );
};

/* ============ 12 · "moins de diversité dans les tenues" — a full wardrobe empties down to one tee ============ */
export const LessIsTee: React.FC = () => {
  const { f, at } = useT();
  const g = ["tweed_suit", "knit_blue", "k_suede", "check_coat", "tee1", "waxed", "k_coat", "knit_cream", "waxed2"];
  const off = [4, 0, 6, 2, 99, 3, 1, 7, 5];
  const a0 = at(32.88);
  const c = p01(f, at(33.35), at(33.35) + 24, Easing.bezier(0.6, 0, 0.1, 1));
  return (
    <AbsoluteFill style={{ background: "#E9E2D4", overflow: "hidden" }}>
      {g.map((s, i) => {
        const inn = p01(f, -4 + i * 1.2, 14 + i * 1.2);
        const out = off[i] === 99 ? 0 : p01(f, a0 + off[i] * 2, a0 + off[i] * 2 + 9, smooth);
        const cx = 200 + (i % 3) * 340, cy = 470 + Math.floor(i / 3) * 450;
        const me = off[i] === 99;
        return (
          <div key={s} style={{ position: "absolute", left: me ? cx + (540 - cx) * c : cx, top: me ? cy : cy, translate: "-50% -50%", scale: String((0.8 + 0.2 * inn) * (1 - 0.25 * out) * (me ? 1 + 1.15 * c : 1)), opacity: inn * (1 - out), filter: out ? `blur(${out * 9}px)` : undefined, zIndex: me ? 5 : 1 }}>
            <Img src={A(`${s}.png`)} style={{ height: 390, maxWidth: 360, objectFit: "contain", display: "block", filter: SH }} />
          </div>
        );
      })}
      <T at={32.56} x={540} y={130} size={92} align="center" color={P.ink} stagger={0.4}>un petit peu moins de</T>
      <T at={33.1} x={540} y={1470} size={250} it align="center" color={P.ink} stagger={0.9}>diversité</T>
      <T at={33.62} x={540} y={1730} size={84} align="center" color={P.ink} stagger={0.4}>dans les tenues,</T>
    </AbsoluteFill>
  );
};

/* ============ 13 · "en dessous de sa tenue de travail" — camera climbs the apron up to the tee ============ */
export const Underneath: React.FC = () => {
  const { f, at } = useT();
  const k = p01(f, 0, 34, Easing.bezier(0.5, 0, 0.1, 1));
  return (
    <AbsoluteFill style={{ background: P.blue, overflow: "hidden" }}>
      <Img src={A("apron.png")} style={{ position: "absolute", width: 1180, left: -50, top: -30 - 560 * (1 - k), filter: SH }} />
      <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(18,32,60,0) 60%, rgba(18,32,60,.85) 100%)" }} />
      <T at={37.3} x={540} y={1370} size={250} it align="center">en dessous</T>
      <T at={37.62} x={540} y={1640} size={100} align="center" stagger={0.5}>de sa tenue de travail.</T>
    </AbsoluteFill>
  );
};

/* ============ 14 · the outfit, laid flat, piece by piece ============ */
export const FlatLay: React.FC = () => {
  const { f, at } = useT();
  const a = travel(f, at(39.18), 18, -1100), b = travel(f, at(40.95), 22, 1200);
  const land = 1 - p01(f, at(40.2), at(40.2) + 14);
  const heavy = f >= at(40.2) ? land * 0.05 : 0;
  return (
    <AbsoluteFill style={{ background: "#B9CBCB", overflow: "hidden" }}>
      <AbsoluteFill style={{ background: "linear-gradient(115deg, rgba(255,255,255,.4), rgba(255,255,255,0) 45%, rgba(20,40,45,.16))" }} />
      {f >= at(40.95) ? <Cut id="tr" src="trousers.png" x={150} y={880} w={345} dy={b.d} vy={b.v} rot={-2 * p01(f, at(41), at(41) + 24)} /> : null}
      {f >= at(39.18) ? <Cut id="te" src="tee1.png" x={20} y={250} w={620} dy={a.d} vy={a.v} rot={-3} scale={1 + heavy} /> : null}
      <T at={39.2} x={690} y={330} size={66} color={P.ink} stagger={0.4}>un tee-shirt</T>
      <T at={39.95} x={684} y={400} size={176} color="#FFFFFF" stagger={1}>blanc</T>
      <T at={40.2} x={684} y={575} size={176} it color={P.ink} stagger={1}>épais</T>
      <T at={40.9} x={560} y={1130} size={58} color={P.ink} stagger={0.4}>un pantalon de travail</T>
      <T at={41.88} x={552} y={1190} size={286} color="#0E0E10" stagger={1.4}>noir.</T>
    </AbsoluteFill>
  );
};

/* ============ 15 · "tous les matins, la même chose" — days flip, the tee never moves ============ */
export const EveryMorning: React.FC = () => {
  const { f, at } = useT();
  const D = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"];
  const bg = ["#D8C9AE", "#A9C6C8", "#E3B9A0", "#C5CDB4", "#E9DFCC", "#B7B4C4", "#D8C9AE"];
  const a0 = at(43.2), step = (at(45.35) - a0) / 7;
  const u = Math.max(0, Math.min(6.999, (f - a0) / step)), i = Math.floor(u);
  const p = p01((u - i) * step, 0, 7);
  return (
    <AbsoluteFill style={{ background: bg[i], overflow: "hidden" }}>
      {i > 0 ? <div style={{ position: "absolute", inset: 0, background: bg[i - 1], clipPath: `inset(0 0 ${p * 100}% 0)` }} /> : null}
      <div style={{ position: "absolute", left: 0, right: 0, top: 170, height: 330, overflow: "hidden", textAlign: "center", fontFamily: "InstrumentSerif", fontSize: 280, lineHeight: "330px", letterSpacing: "-0.03em", color: P.ink }}>
        {i > 0 ? <div style={{ position: "absolute", inset: 0, translate: `0 ${-p * 100}%` }}>{D[i - 1]}</div> : null}
        <div style={{ position: "absolute", inset: 0, translate: `0 ${(1 - p) * 100}%` }}>{D[i]}</div>
      </div>
      <Img src={A("tee1.png")} style={{ position: "absolute", width: 860, left: 110, top: 530, filter: SH, scale: String(0.94 + 0.06 * p01(f, 0, 18)) }} />
      <T at={43.2} out={43.95} x={540} y={1610} size={110} it align="center" color={P.ink} stagger={0.4}>Tous les matins,</T>
      <T at={43.95} out={44.95} x={540} y={1610} size={110} align="center" color={P.ink} stagger={0.4}>il porte la même chose</T>
      <T at={44.95} x={540} y={1560} size={84} align="center" color={P.ink} stagger={0.35}>et il ne se pose</T>
      <T at={45.56} x={540} y={1650} size={130} it align="center" color={P.ink} stagger={0.5}>aucune question.</T>
    </AbsoluteFill>
  );
};

/* ============ 16 · "complètement assumé" — flash, straight-on portrait, he holds the frame ============ */
export const Assume: React.FC = () => {
  const { f, at } = useT();
  const z = 1.18 - 0.14 * p01(f, 0, 30) + f * 0.0005;
  return (
    <AbsoluteFill style={{ background: "#0F1720", overflow: "hidden" }}>
      <Img src={A("s_carmy_rue.jpg")} style={{ position: "absolute", height: 1420, left: -500, top: 0, scale: String(z), transformOrigin: "36% 30%" }} />
      <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(15,23,32,0) 48%, #0F1720 74%)" }} />
      <T at={46.6} x={540} y={1330} size={100} align="center" stagger={0.4}>{"Et c’est complètement"}</T>
      <T at={46.9} x={540} y={1420} size={330} it align="center" stagger={0.8}>assumé.</T>
      <AbsoluteFill style={{ background: "#fff", opacity: 0.85 * (1 - p01(f, 1, 11)) }} />
    </AbsoluteFill>
  );
};

/* ============ 17 · "c'est un uniforme" — a rail of identical tees slides in behind her ============ */
export const Rail: React.FC = () => {
  const { f, at } = useT();
  const a0 = at(50.1);
  if (f < a0 - 2) return <Her from={48.9} to={51.4} />;
  const X = travel(f, a0, 34, 1500);
  const o = 1 - p01(f, at(51.22), at(51.22) + 6, smooth);
  return (
    <>
      <div style={{ position: "absolute", inset: 0, isolation: "isolate", zIndex: 0, opacity: o }}>
        <div style={{ position: "absolute", left: -40, top: 96, height: 12, width: 1160, background: "linear-gradient(180deg,#6B5138,#2C1E13)", boxShadow: "0 10px 14px rgba(40,24,10,.3)", scale: `${p01(f, a0 - 2, a0 + 12)} 1`, transformOrigin: "0 50%" }} />
        {[0, 1, 2, 3, 4, 5].map((i) => {
          const sway = Math.sin(f / 9 + i * 0.7) * X.v * 0.12 + Math.sin(f / 20 + i) * 0.6;
          return (
            <div key={i} style={{ position: "absolute", left: -110 + i * 208 + X.d * (1 + i * 0.12), top: 100, width: 400, transformOrigin: "50% 0", rotate: `${-X.v * 0.16 + sway}deg`, zIndex: i }}>
              <svg width={400} height={90} style={{ position: "absolute", top: -8, overflow: "visible" }}><path d="M200 12 C214 -4 222 18 202 28 L202 44 L110 86 M202 44 L292 86" fill="none" stroke="#3A2A1C" strokeWidth={6} strokeLinecap="round" /></svg>
              <Img src={A("tee1.png")} style={{ width: 400, marginTop: 58, filter: "drop-shadow(-10px 14px 14px rgba(30,20,10,.32))", display: "block" }} />
            </div>
          );
        })}
      </div>
      <Her from={48.9} to={51.4} />
    </>
  );
};

/* ============ 19 · Kendall Roy — his raised hands push his own name apart ============ */
export const KendallIntro: React.FC = () => {
  const { f, at } = useT();
  const o = p01(f, at(53.95), at(53.95) + 26, Easing.bezier(0.3, 0, 0, 1));
  const Y = travel(f, 0, 22, 420);
  return (
    <AbsoluteFill style={{ background: "#8E9AA3", overflow: "hidden" }}>
      <Img src={A("s_ken_vert.jpg")} style={{ position: "absolute", height: 2100, left: -120 - f * 1.2, top: -60, filter: "blur(9px) brightness(.6) saturate(.8)" }} />
      <div style={{ position: "absolute", left: 540, top: 250, translate: "-50% 0", fontFamily: "InstrumentSerif", fontSize: 330, lineHeight: 1, letterSpacing: `${-0.24 + 0.215 * o}em`, color: P.cream, whiteSpace: "nowrap", opacity: p01(f, 0, 8) }}>Kendall</div>
      <div style={{ position: "absolute", left: 540, top: 540, translate: "-50% 0", fontFamily: "InstrumentSerif", fontStyle: "italic", fontSize: 330, lineHeight: 1, letterSpacing: `${-0.24 + 0.32 * o}em`, color: P.cream, whiteSpace: "nowrap", opacity: p01(f, at(54.15), at(54.15) + 8) }}>Roy</div>
      <Cut id="kr" src="p_kendall_cap.png" x={10} y={790} w={1060} dy={Y.d} vy={Y.v} filter="brightness(1.4) contrast(.95)" scale={0.96 + 0.05 * o} origin="50% 100%" />
      <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(20,24,30,0) 72%, rgba(20,24,30,.8) 100%)" }} />
      <T at={54.88} x={540} y={1650} size={120} it align="center">dans Succession</T>
    </AbsoluteFill>
  );
};

/* ============ 20 · "il plaît pas à tout le monde" — the picture itself does not agree: sliced and offset ============ */
export const Slats: React.FC = () => {
  const { f, at } = useT();
  const n = 5, w = 1080 / n;
  const br = p01(f, at(58.8), at(58.8) + 20, Easing.bezier(0.6, 0, 0.1, 1));
  return (
    <AbsoluteFill style={{ background: "#1D1C1A", overflow: "hidden" }}>
      {Array.from({ length: n }, (_, i) => {
        const p = p01(f, i * 2.2 - 3, i * 2.2 + 17);
        const dy = (i % 2 ? 1 : -1) * ((1 - p) * 1500 + br * (70 + 26 * i));
        return (
          <div key={i} style={{ position: "absolute", left: i * w, top: 160, width: w + 1, height: 1180, overflow: "hidden", translate: `0 ${dy}px` }}>
            <Img src={A("s_ken_canape.jpg")} style={{ position: "absolute", height: 1180, left: -640 - i * w, top: 0, filter: br && i % 2 ? `grayscale(${br * 0.9})` : undefined }} />
          </div>
        );
      })}
      <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(29,28,26,0) 58%, #1D1C1A 78%)" }} />
      <T at={58.3} x={540} y={1370} size={170} align="center" stagger={0.7}>il plaît pas</T>
      <T at={58.86} x={540} y={1550} size={170} it align="center" stagger={0.6}>à tout le monde.</T>
    </AbsoluteFill>
  );
};

/* ============ 20b · "je vous spoile pas" — the ending is written on the wall, out of focus ============ */
export const Spoiler: React.FC = () => {
  const { f, at } = useT();
  const o = p01(f, at(59.42), at(59.42) + 14) * (1 - p01(f, at(61.0), at(61.0) + 10, smooth));
  const tease = Math.sin(Math.min(1, Math.max(0, (f - at(59.7)) / 26)) * Math.PI);
  return (
    <div style={{ position: "absolute", left: 0, right: 0, top: 120, textAlign: "center", opacity: o, fontFamily: "InstrumentSerif", color: "#2B1C12", lineHeight: 1.02, letterSpacing: "-0.02em" }}>
      <div style={{ fontSize: 92, translate: `0 ${(1 - o) * 30}px` }}>À la toute fin, Kendall</div>
      <div style={{ fontSize: 170, fontStyle: "italic", filter: `blur(${22 - tease * 9}px)`, translate: `0 ${(1 - o) * 50}px` }}>regarde la série</div>
    </div>
  );
};

/* ============ 21 · "quiet luxury" — nothing moves but the light ============ */
export const Quiet: React.FC = () => {
  const { f, at } = useT();
  const l = p01(f, 4, 60, soft);
  return (
    <AbsoluteFill style={{ background: "#1A1B1D", overflow: "hidden" }}>
      <Img src={A("s_ken_casquette.jpg")} style={{ position: "absolute", height: 1330, left: -260 - f * 0.45, top: 0, filter: `brightness(${0.55 + 0.75 * l})` }} />
      <AbsoluteFill style={{ background: `linear-gradient(${100 + l * 14}deg, rgba(255,238,210,0) ${l * 70 - 25}%, rgba(255,238,210,.13) ${l * 70}%, rgba(255,238,210,0) ${l * 70 + 25}%)` }} />
      <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(26,27,29,0) 44%, #1A1B1D 69%)" }} />
      <T at={62.1} out={63.62} x={540} y={1420} size={74} align="center" stagger={0.35}>Ici, on a vraiment joué sur le</T>
      <T at={63.72} x={540} y={1390} size={132} align="center" ls="0.3em" stagger={2.4} style={{ opacity: 0.92, marginLeft: 20 }}>quiet</T>
      <T at={64.18} x={540} y={1540} size={132} it align="center" ls="0.22em" stagger={2} style={{ opacity: 0.92, marginLeft: 14 }}>luxury</T>
    </AbsoluteFill>
  );
};

/* ============ 22 · "à la Theo James, mais on s'écarte" — Kendall physically pushes Eddie out ============ */
export const PushOut: React.FC = () => {
  const { f, at } = useT();
  const a = p01(f, at(65.7), at(65.7) + 20, Easing.bezier(0.5, 0, 0.1, 1));
  const b = p01(f, at(66.5), at(66.5) + 28, Easing.bezier(0.7, 0, 0.1, 1));
  const x = 1080 - 540 * a - 540 * b;
  return (
    <AbsoluteFill style={{ overflow: "hidden", background: "#7A5E42" }}>
      <div style={{ position: "absolute", inset: 0, translate: `${-270 * a - 820 * b}px 0` }}>
        <Cut id="s1" src="p_eddie.png" x={-60} y={745} w={1200} scale={1.06 - 0.06 * a} origin="50% 100%" />
      </div>
      <div style={{ position: "absolute", top: 0, bottom: 0, left: x, width: 1080, background: "#A7B0B4", overflow: "hidden" }}>
        <div style={{ position: "absolute", left: -270 * (1 - b) , top: 0, width: 1080, height: 1920 }}>
          <Cut id="s2" src="p_kendall.png" x={60} y={625} w={1050} filter="brightness(1.55) contrast(.92)" />
        </div>
      </div>
      <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(25,18,12,.12), rgba(25,18,12,0) 40%, rgba(25,18,12,0) 66%, rgba(25,18,12,.72) 100%)" }} />
      <T at={64.86} out={66.1} x={540} y={200} size={90} align="center" stagger={0.4}>un peu à la</T>
      <T at={65.3} out={66.1} x={540} y={300} size={230} it align="center" stagger={0.7}>Theo James,</T>
      <T at={66.24} x={540} y={210} size={118} align="center" stagger={0.4}>{"mais on s’écarte"}</T>
      <T at={66.86} x={540} y={325} size={192} it align="center" stagger={0.6}>complètement</T>
      <T at={67.2} x={540} y={1650} size={118} align="center" stagger={0.5}>du côté anglais.</T>
    </AbsoluteFill>
  );
};

/* ============ 23 · "old fashion" — silent-film iris on a black & white print ============ */
export const Iris: React.FC = () => {
  const { f, at } = useT();
  const o = p01(f, -2, 24, Easing.bezier(0.5, 0, 0.1, 1));
  const j = Math.floor(f / 2);
  return (
    <AbsoluteFill style={{ background: "#0E0C0A", overflow: "hidden" }}>
      <div style={{ position: "absolute", inset: 0, clipPath: `circle(${o * 72}% at 52% 38%)` }}>
        <Img src={A("s_ken_manteau.jpg")} style={{ position: "absolute", height: 1420, left: -1010 - f * 0.9, top: 30, filter: "grayscale(1) sepia(.28) contrast(1.12) brightness(1.5)", translate: `${(random(j) - 0.5) * 3}px ${(random(j + 9) - 0.5) * 4}px` }} />
        <AbsoluteFill style={{ background: `rgba(255,240,210,${0.02 + random(j + 3) * 0.05})` }} />
        <AbsoluteFill style={{ background: "radial-gradient(70% 55% at 52% 38%, rgba(0,0,0,0) 55%, rgba(14,12,10,.92) 100%)" }} />
      </div>
      <T at={68.24} x={540} y={1440} size={84} align="center" color="#EADFC8" stagger={0.35}>un côté un petit peu plus</T>
      <T at={69.72} x={540} y={1535} size={226} it align="center" color="#EADFC8" stagger={0.9}>old fashion</T>
    </AbsoluteFill>
  );
};

/* ============ 24 · "couleurs assez sourdes" — four muted swatches close like drawers, one piece in each ============ */
export const MutedColumns: React.FC = () => {
  const { f } = useT();
  const c = [["#6B6455", "k_coat.png", 330, 1.35], ["#9A9384", "k_suede.png", 470, 1.12], ["#B5A48D", "k_loafer.png", 470, 1.1], ["#575259", "k_cap.png", 440, 1.7]] as const;
  return (
    <AbsoluteFill style={{ background: "#2F2A26", overflow: "hidden" }}>
      {c.map(([bg, src, w, br], i) => {
        const l = i % 2 === 0, p = p01(f, i * 2 - 4, i * 2 + 14), q = p01(f, i * 2, i * 2 + 26);
        return (
          <div key={src} style={{ position: "absolute", left: l ? 0 : 540, top: i < 2 ? 0 : 680, width: 541, height: 681, background: bg, translate: `${(l ? -1 : 1) * (1 - p) * 560}px 0`, overflow: "hidden" }}>
            <Img src={A(src)} style={{ position: "absolute", width: w, left: "50%", top: "50%", translate: `calc(-50% + ${(l ? -1 : 1) * (1 - q) * 260}px) -50%`, filter: `brightness(${br}) ${SH}` }} />
          </div>
        );
      })}
      <T at={71.22} x={540} y={1400} size={120} align="center" stagger={0.4}>Des couleurs assez</T>
      <T at={71.9} x={540} y={1510} size={260} it align="center" stagger={0.7}>sourdes.</T>
    </AbsoluteFill>
  );
};

/* ============ 25 · "pas un bon respect de la colorimétrie" — colour-analysis fan opens behind him, on the wrong tones ============ */
export const Fan: React.FC = () => {
  const { f, at } = useT();
  const cols = ["#C98B5E", "#D9B778", "#B7A45B", "#8E9A57", "#5E8453", "#2F6B4B", "#2C6F78", "#4A6D97", "#6C5F92", "#94567F", "#B7525C", "#CE6F4F"];
  const o = p01(f, at(72.55), at(72.55) + 34, Easing.bezier(0.3, 0, 0.1, 1));
  const turn = p01(f, at(73.5), at(74.6), Easing.bezier(0.5, 0, 0.2, 1));
  const Y = travel(f, 0, 22, 420);
  return (
    <AbsoluteFill style={{ background: "#EFE8DB", overflow: "hidden" }}>
      <div style={{ position: "absolute", left: 560, top: 1330, rotate: `${-14 + turn * 62}deg` }}>
        {cols.map((c, i) => (
          <div key={c} style={{ position: "absolute", left: -130, top: -1450, width: 290, height: 1450, background: `linear-gradient(90deg, rgba(0,0,0,.16), rgba(255,255,255,.1) 40%, rgba(0,0,0,0)), ${c}`, transformOrigin: "50% 100%", rotate: `${(i - 5.5) * 30 * o}deg`, boxShadow: "0 0 26px rgba(30,20,10,.22)" }} />
        ))}
      </div>
      <Cut id="fan" src="p_kendall.png" x={-10} y={630} w={1060} dy={Y.d} vy={Y.v} filter="brightness(1.6) contrast(.92)" />
      <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(20,14,10,0) 58%, rgba(20,14,10,.86) 92%)" }} />
      <T at={72.45} x={540} y={1370} size={96} align="center" stagger={0.35}>pas un super bon respect</T>
      <T at={74.1} x={540} y={1470} size={218} it align="center" stagger={0.6}>colorimétrie</T>
      <T at={74.94} x={540} y={1720} size={84} align="center" stagger={0.4}>selon moi.</T>
    </AbsoluteFill>
  );
};

/* ============ 26 · "des matières qui se voient de près" — one continuous move into the suede ============ */
export const CloseUp: React.FC = () => {
  const { f, at } = useT();
  const z = interpolate(f, [0, at(78.5)], [0, 1], { ...clamp, easing: Easing.bezier(0.55, 0, 0.15, 1) });
  const s = 0.86 * Math.pow(2.5, z);
  return (
    <AbsoluteFill style={{ background: "#CFC6B8", overflow: "hidden" }}>
      <Img src={A("k_suede.png")} style={{ position: "absolute", width: 1145, left: -32, top: 330, transformOrigin: "36% 42%", scale: String(s), rotate: `${z * -7}deg`, translate: `${z * 150}px ${z * 40}px`, filter: `${SH} brightness(${1.02 + z * 0.1}) contrast(${1 + z * 0.1})` }} />
      <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(30,24,20,0) 60%, rgba(30,24,20,.74) 100%)" }} />
      <T at={76.4} out={76.98} x={540} y={1480} size={220} it align="center" stagger={0.7}>texture,</T>
      <T at={77.0} x={540} y={1400} size={104} align="center" stagger={0.35}>des matières qui se voient</T>
      <T at={77.85} x={540} y={1500} size={270} it align="center" stagger={0.8}>de près.</T>
    </AbsoluteFill>
  );
};

/* ============ 27 · "ça dépend des fois" — the one loud frame ============ */
export const Loud: React.FC = () => {
  const { f, at } = useT();
  const k = travel(f, 0, 14, -900);
  return (
    <AbsoluteFill style={{ background: P.orange, overflow: "hidden" }}>
      <Cut id="gl" src="k_glasses.png" x={85} y={575} w={910} dy={k.d} vy={k.v} rot={-7 + k.d * 0.01} scale={1.02 + f * 0.002} />
      <T at={80.24} x={540} y={1200} size={230} it align="center" stagger={0.5}>ça dépend</T>
      <T at={80.55} x={540} y={1430} size={150} align="center" stagger={0.5}>des fois.</T>
    </AbsoluteFill>
  );
};

/* ============ 28 · vote — three portraits drop in above her ============ */
export const Vote: React.FC = () => {
  const { f, at } = useT();
  const c = [
    { n: "Eddie", src: "s_eddie_tweed.jpg", s: 81.1, h: 560, l: -330, t: -18 },
    { n: "Carmy", src: "s_carmy_cuisine.jpg", s: 81.36, h: 660, l: -505, t: 0 },
    { n: "Kendall", src: "s_ken_casquette.jpg", s: 81.62, h: 560, l: -160, t: -26, fl: "brightness(1.35)" },
  ];
  return (
    <>
      {c.map((p, i) => {
        const k = p01(f, at(p.s), at(p.s) + 20);
        return (
          <div key={p.n} style={{ position: "absolute", left: 60 + i * 330, top: 110, width: 300, height: 350, perspective: 900 }}>
            <div style={{ width: 300, height: 350, overflow: "hidden", transformOrigin: "50% 0", transform: `rotateX(${(1 - k) * -88}deg)`, opacity: Math.min(1, k * 3), boxShadow: "0 22px 40px rgba(40,24,10,.34)", position: "relative" }}>
              <Img src={A(p.src)} style={{ position: "absolute", height: p.h, left: p.l, top: p.t, filter: p.fl }} />
              <div style={{ position: "absolute", inset: 0, background: "linear-gradient(180deg, rgba(20,12,8,0) 60%, rgba(20,12,8,.72))" }} />
              <div style={{ position: "absolute", left: 0, right: 0, bottom: 10, textAlign: "center", fontFamily: "InstrumentSerif", fontStyle: "italic", fontSize: 62, lineHeight: 1, color: P.cream }}>{p.n}</div>
            </div>
          </div>
        );
      })}
    </>
  );
};
