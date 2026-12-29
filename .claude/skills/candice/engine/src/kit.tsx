/**
 * KIT CANDICE — the locked visual language. Never edit it for one video: scenes are built WITH it.
 * One typeface (Instrument Serif, roman + italic), one easing (expo-out), directional motion blur, no bounce.
 * Every `at` is in SECONDS of the cut video (same clock as words.json).
 */
import React, { createContext, useContext } from "react";
import { AbsoluteFill, Easing, Img, interpolate, staticFile, useCurrentFrame } from "remotion";

export const FPS = 30;
export const SERIF = "InstrumentSerif";
export const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
export const expo = Easing.bezier(0.16, 1, 0.3, 1); // every entrance
export const smooth = Easing.bezier(0.65, 0, 0.35, 1); // fades, exits
export const heavy = Easing.bezier(0.6, 0, 0.1, 1); // big moves: doors, camera, objects pushed
export const SHADOW = "drop-shadow(0 34px 38px rgba(30,18,8,.34)) drop-shadow(0 6px 9px rgba(30,18,8,.22))";
export const p01 = (f: number, a: number, b: number, e = expo) => interpolate(f, [a, b], [0, 1], { ...clamp, easing: e });
export const img = (name: string) => staticFile(`img/${name}`);

const Start = createContext(0);
export const SceneStart = Start.Provider;

/** f = local frame; at(sec) = local frame of a moment; k(sec, dur) = 0→1 progress starting on that word. */
export const useT = () => {
  const f = useCurrentFrame();
  const start = useContext(Start);
  const at = (sec: number) => sec * FPS - start;
  return { f, at, k: (sec: number, dur = 16, e = expo) => p01(f, at(sec) - 2, at(sec) - 2 + dur, e) };
};

/** Travel from an offset to rest: d = offset now, v = speed (feeds the motion blur). */
export const travel = (f: number, a: number, dur: number, from: number, e = expo) => {
  const at = (x: number) => from * (1 - p01(x, a, a + dur, e));
  return { d: at(f), v: at(f) - at(f - 1) };
};

export const MBlur: React.FC<{ id: string; vx?: number; vy?: number; style?: React.CSSProperties; children: React.ReactNode }> = ({ id, vx = 0, vy = 0, style, children }) => {
  const bx = Math.min(28, Math.abs(vx) * 0.3), by = Math.min(28, Math.abs(vy) * 0.3);
  const on = bx + by > 0.5;
  return (
    <div style={{ ...style, filter: on ? `url(#${id})` : undefined }}>
      {on ? <svg width={0} height={0} style={{ position: "absolute" }}><filter id={id} x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation={`${bx.toFixed(2)} ${by.toFixed(2)}`} /></filter></svg> : null}
      {children}
    </div>
  );
};

type TxtP = { at: number; out?: number; x: number; y: number; size: number; color?: string; it?: boolean; align?: "left" | "center" | "right"; ls?: string; stagger?: number; style?: React.CSSProperties; children: string };
/** THE text effect: serif line whose letters rise one after the other out of a mask. */
export const T: React.FC<TxtP> = ({ at: s, out, x, y, size, color = "#F4EFE6", it, align = "left", ls = "-0.02em", stagger = 0.7, style, children }) => {
  const { f, at } = useT();
  const a = at(s) - 2;
  const o = out === undefined ? 0 : p01(f, at(out) - 6, at(out) + 3, smooth);
  if (f < a - 1 || o >= 1) return null;
  const words = children.split(" ");
  let n = 0;
  return (
    <div style={{ position: "absolute", left: x, top: y, translate: `${align === "left" ? 0 : align === "center" ? -50 : -100}% 0`, whiteSpace: "nowrap", fontFamily: SERIF, fontStyle: it ? "italic" : "normal", fontSize: size, letterSpacing: ls, lineHeight: 1.12, color, ...style }}>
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

/** A cut-out (transparent PNG in public/img) with its soft shadow and motion blur. */
export const Cut: React.FC<{ src: string; id: string; x: number; y: number; w: number; dx?: number; dy?: number; vx?: number; vy?: number; rot?: number; o?: number; scale?: number; z?: number; origin?: string; filter?: string; shadow?: string }> = ({ src, id, x, y, w, dx = 0, dy = 0, vx = 0, vy = 0, rot = 0, o = 1, scale = 1, z, origin, filter = "", shadow = SHADOW }) => (
  <MBlur id={id} vx={vx} vy={vy} style={{ position: "absolute", left: x, top: y, width: w, translate: `${dx}px ${dy}px`, rotate: `${rot}deg`, scale: String(scale), opacity: o, zIndex: z, transformOrigin: origin }}>
    <Img src={img(src)} style={{ width: "100%", display: "block", filter: `${filter} ${shadow}` }} />
  </MBlur>
);

/** Her, cut out: put it after what must be behind her. Prefer <Behind>, which cannot be misordered. */
export const Her: React.FC<{ from: number; to: number }> = ({ from, to }) => {
  const { f, at } = useT();
  const src = Math.round(f - at(0));
  if (src < Math.round(from * FPS) || src >= Math.round(to * FPS)) return null;
  return <Img src={img(`matte/${String(src).padStart(5, "0")}.webp`)} style={{ position: "absolute", inset: 0, width: 1080, height: 1920, zIndex: 1 }} />;
};

/** Wraps whatever sits BEHIND her: isolated so nothing inside can ever pass over her head. */
export const Behind: React.FC<{ from: number; to: number; children: React.ReactNode }> = ({ from, to, children }) => {
  const { f, at } = useT();
  const src = Math.round(f - at(0));
  const on = src >= Math.round(from * FPS) && src < Math.round(to * FPS);
  if (!on) return null;
  const o = 1 - p01(src, Math.round(to * FPS) - 6, Math.round(to * FPS) - 1, smooth);
  return (
    <>
      <div style={{ position: "absolute", inset: 0, isolation: "isolate", zIndex: 0, opacity: o }}>{children}</div>
      <Her from={from} to={to} />
    </>
  );
};
