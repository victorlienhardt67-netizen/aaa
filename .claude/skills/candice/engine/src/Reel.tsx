/** Assembles the plan: face-cam scenes ("fc") and full-screen scenes ("md"), fluid changes, locked captions. */
import React from "react";
import { AbsoluteFill, interpolate, Sequence, staticFile, useCurrentFrame } from "remotion";
import { Video } from "@remotion/media";
import { FPS, SceneStart, SERIF, clamp, expo, smooth, useT } from "./kit";
import style from "./style.json";
import cuts from "./edit/cuts.json";

export type Word = { t: string; s: number; e: number };
export type Cap = { from: number; big: string }; // one token per SPOKEN word, *word* = italic keyword
export type Zoom = { at: number; scale: number; push?: number };
export type Scene =
  | { kind: "fc"; from: number; caps: Cap[]; zooms?: Zoom[]; behind?: React.ReactNode; over?: React.ReactNode; capY?: number }
  | { kind: "md"; from: number; node: React.ReactNode };
export type Plan = { words: Word[]; end: number; face: { x: number; y: number }; scenes: Scene[] };

const OV = 8, TAIL = 24;

const Captions: React.FC<{ words: Word[]; caps: Cap[]; y: number }> = ({ words, caps, y }) => {
  const { f, at } = useT();
  const groups = caps.map((c) => {
    let i = words.findIndex((w) => w.s >= c.from - 0.06);
    return c.big.split(/\s+/).filter(Boolean).map((t) => ({ t, s: words[Math.min(i++, words.length - 1)].s }));
  });
  const g = groups.filter((x) => f >= at(x[0].s) - 1).pop();
  if (!g) return null;
  return (
    <div style={{ position: "absolute", left: 90, right: 90, top: y, textAlign: "center", fontFamily: SERIF, fontSize: style.captionSize, letterSpacing: "-0.01em", lineHeight: 1.12, color: style.captionColor, textShadow: "0 2px 5px rgba(20,12,6,.55), 0 4px 30px rgba(20,12,6,.6)" }}>
      {g.map((t, i) => {
        const em = /^\*.*\*[,.!?:;]*$/.test(t.t);
        const p = interpolate(f, [at(t.s) - 1, at(t.s) + 6], [0, 1], { ...clamp, easing: expo });
        return <span key={i} style={{ display: "inline-block", marginRight: "0.24em", opacity: p, translate: `0 ${(1 - p) * 10}px`, ...(em ? { fontStyle: "italic", fontSize: `${style.captionEmScale}em`, lineHeight: 0.9 } : {}) }}>{t.t.replace(/\*/g, "")}</span>;
      })}
    </div>
  );
};

const Face: React.FC<{ s: Extract<Scene, { kind: "fc" }>; plan: Plan; start: number; last: boolean; len: number }> = ({ s, plan, start, last, len }) => {
  const { f, at } = useT();
  let z = 1;
  for (const q of s.zooms ?? []) { const a = at(q.at); if (f >= a) z = q.push ? interpolate(f, [a, a + q.push], [z, q.scale], { ...clamp, easing: smooth }) : q.scale; }
  // every jump cut of the rush is softened: the frame alternates between two sizes (never twice within 1.2 s)
  let tight = false, prev = -9;
  for (const c of cuts as number[]) { if (c < s.from + 0.2 || c - prev < 1.2) continue; if (f >= Math.round(at(c))) { tight = !tight; prev = c; } }
  if (tight) z *= style.cutPunch;
  const land = start === 0 ? 0 : interpolate(f, [0, 6], [1, 0], { ...clamp, easing: expo });
  const fade = last ? interpolate(f, [len - 14, len - 1], [0, 1], clamp) : 0;
  const c = style.captionShade;
  return (
    <AbsoluteFill style={{ background: "#000", overflow: "hidden" }}>
      <AbsoluteFill style={{ scale: String(z * (1 + 0.06 * land)), transformOrigin: `${plan.face.x}px ${plan.face.y}px`, filter: land > 0.02 ? `blur(${land * 10}px)` : undefined }}>
        <Video src={staticFile("media/cut.mp4")} trimBefore={start} muted style={{ width: "100%", height: "100%", objectFit: "cover" }} />
        {s.behind}
      </AbsoluteFill>
      <AbsoluteFill style={{ background: `linear-gradient(180deg, rgba(26,17,10,0) 55%, rgba(26,17,10,${c}) 68%, rgba(26,17,10,${c}) 80%, rgba(26,17,10,${c * 0.6}) 100%)` }} />
      {s.over}
      <Captions words={plan.words} caps={s.caps} y={s.capY ?? style.captionY} />
      <AbsoluteFill style={{ background: "#000", opacity: fade }} />
    </AbsoluteFill>
  );
};

const FlowIn: React.FC<{ on: boolean; children: React.ReactNode }> = ({ on, children }) => {
  const f = useCurrentFrame();
  const k = interpolate(f, [0, OV], [0, 1], { ...clamp, easing: expo });
  if (!on || k >= 1) return <>{children}</>;
  return <AbsoluteFill style={{ opacity: Math.min(1, k * 1.6), scale: String(1.07 - 0.07 * k), filter: `blur(${(1 - k) * 14}px)` }}>{children}</AbsoluteFill>;
};
const Drift: React.FC<{ len: number; children: React.ReactNode }> = ({ len, children }) => {
  const f = useCurrentFrame();
  return <AbsoluteFill style={{ scale: String(interpolate(f, [0, len], [1, 1.035])) }}>{children}</AbsoluteFill>;
};

export const framesOf = (p: Plan) => Math.round(p.end * FPS) + TAIL;
export const makeReel = (p: Plan): React.FC => () => (
  <AbsoluteFill style={{ background: "#000" }}>
    {p.scenes.map((s, i) => {
      const a = i ? Math.round(s.from * FPS) : 0;
      const last = i === p.scenes.length - 1;
      const b = last ? framesOf(p) : Math.round(p.scenes[i + 1].from * FPS);
      return (
        <Sequence key={i} from={a} durationInFrames={b - a + (last ? 0 : OV)}>
          <SceneStart value={a}>
            <FlowIn on={i > 0}>{s.kind === "fc" ? <Face s={s} plan={p} start={a} last={last} len={b - a} /> : <Drift len={b - a}>{s.node}</Drift>}</FlowIn>
          </SceneStart>
        </Sequence>
      );
    })}
  </AbsoluteFill>
);
