/**
 * Candice — motion scenes (v2). Photographic plates (velvet, paper, linen, desk, gilded frame on her
 * black curtain) with real cut-out objects; every move is eased (expo-out), carries a directional
 * motion blur while fast, and the camera never stops drifting. Small, airy typography: a light
 * grotesk + one italic serif accent. Times are SOURCE seconds (useAt()).
 */
import React from "react";
import { AbsoluteFill, Easing, Img, interpolate, staticFile, useCurrentFrame } from "remotion";
import { clamp } from "../lib/anim";
import { useAt } from "../edit/clock";

export const K = { ink: "#141210", cream: "#F4EFE6", brass: "#C8A96A", orange: "#F2622E", green: "#1E4A37" };
export const DISPLAY = "InterTight";
export const SERIF = "InstrumentSerif";

export const expo = Easing.bezier(0.16, 1, 0.3, 1);
export const smooth = Easing.bezier(0.65, 0, 0.35, 1);
const accel = Easing.bezier(0.5, 0, 0.75, 0);
export const p01 = (f: number, a: number, b: number, e = expo) => interpolate(f, [a, b], [0, 1], { ...clamp, easing: e });

/** width / height of each cut-out, so layouts can be computed. */
const AR: Record<string, number> = { tracker: 897 / 713, pens: 1400 / 609, notebook: 1119 / 712, keyring: 1006 / 923, keyboard: 1400 / 579, organizer: 1400 / 749, tote: 844 / 1002, envelope: 895 / 966 };

type Line = { at: number; text: string };

/* ---------------- building blocks ---------------- */

/** Full-bleed photographic plate with a slow camera drift (moves less than the objects: parallax). */
export const Plate: React.FC<{ src: string; drift?: number; dark?: number }> = ({ src, drift = 0.05, dark = 0 }) => {
  const f = useCurrentFrame();
  const s = 1.04 + interpolate(f, [0, 240], [0, drift], clamp);
  return (
    <AbsoluteFill style={{ overflow: "hidden" }}>
      <Img src={staticFile(`img/candice/${src}`)} style={{ width: "100%", height: "100%", objectFit: "cover", scale: String(s), translate: `0 ${interpolate(f, [0, 240], [0, -18], clamp)}px` }} />
      <AbsoluteFill style={{ background: "radial-gradient(110% 80% at 50% 45%, rgba(0,0,0,0) 50%, rgba(0,0,0,.45) 100%)" }} />
      {dark ? <AbsoluteFill style={{ background: `rgba(0,0,0,${dark})` }} /> : null}
    </AbsoluteFill>
  );
};

/** Directional motion blur from the element's own velocity (px/frame). */
export const MBlur: React.FC<{ id: string; vx: number; vy: number; children: React.ReactNode; style?: React.CSSProperties }> = ({ id, vx, vy, children, style }) => {
  const bx = Math.min(28, Math.abs(vx) * 0.3);
  const by = Math.min(28, Math.abs(vy) * 0.3);
  const on = bx + by > 0.5;
  return (
    <div style={{ ...style, filter: on ? `url(#${id})` : undefined }}>
      {on ? (
        <svg width={0} height={0} style={{ position: "absolute" }}>
          <filter id={id} x="-30%" y="-30%" width="160%" height="160%">
            <feGaussianBlur stdDeviation={`${bx.toFixed(2)} ${by.toFixed(2)}`} />
          </filter>
        </svg>
      ) : null}
      {children}
    </div>
  );
};

/** A cut-out that travels from an offset to rest (expo), blurred while moving; optional exit. */
export const Obj: React.FC<{ id: string; src: string; at: number; dur?: number; x: number; y: number; w: number; from?: [number, number]; rot?: [number, number]; shadow?: string; out?: number; outTo?: [number, number]; style?: React.CSSProperties; imgFilter?: string }> = ({
  id,
  src,
  at,
  dur = 18,
  x,
  y,
  w,
  from = [0, 600],
  rot = [0, 0],
  shadow = "drop-shadow(0 30px 34px rgba(0,0,0,.45)) drop-shadow(0 6px 8px rgba(0,0,0,.3))",
  out,
  outTo,
  style,
  imgFilter = "",
}) => {
  const f = useCurrentFrame();
  const pos = (fr: number) => {
    const k = p01(fr, at, at + dur);
    const o = out === undefined ? 0 : p01(fr, out, out + 9, accel);
    const to = outTo ?? from;
    return { dx: from[0] * (1 - k) + to[0] * o, dy: from[1] * (1 - k) + to[1] * o, k, o };
  };
  if (f < at) return null;
  const a = pos(f);
  const b = pos(f - 1);
  if (a.o >= 1) return null;
  return (
    <MBlur id={id} vx={a.dx - b.dx} vy={a.dy - b.dy} style={{ position: "absolute", left: x, top: y, width: w, translate: `${a.dx}px ${a.dy}px`, rotate: `${rot[0] * (1 - a.k) + rot[1]}deg`, opacity: Math.min(1, a.k * 4), ...style }}>
      <Img src={staticFile(`img/candice/${src}`)} style={{ width: "100%", display: "block", filter: `${imgFilter} ${shadow}` }} />
    </MBlur>
  );
};

/** Text that rises out of a mask (no box): light and precise. */
export const Rise: React.FC<{ at: number; x: number; y: number; align?: "left" | "center" | "right"; rot?: number; out?: number; children: React.ReactNode }> = ({ at, x, y, align = "left", rot = 0, out, children }) => {
  const f = useCurrentFrame();
  const p = p01(f, at - 2, at + 14);
  const o = out === undefined ? 0 : p01(f, out, out + 8, smooth);
  if (f < at - 2 || o >= 1) return null;
  const tx = align === "left" ? "0" : align === "center" ? "-50%" : "-100%";
  return (
    <div style={{ position: "absolute", left: x, top: y, translate: `${tx} 0`, rotate: `${rot}deg`, textAlign: align, overflow: "hidden", padding: "0.12em 0.08em" }}>
      <div style={{ translate: `0 ${(1 - p) * 110 - o * 110}%`, opacity: Math.min(1, p * 2) * (1 - o) }}>{children}</div>
    </div>
  );
};

export const sans = (size: number, color = K.cream, weight = 300): React.CSSProperties => ({ fontFamily: DISPLAY, fontWeight: weight, fontSize: size, color, letterSpacing: "-0.005em", lineHeight: 1.08, whiteSpace: "nowrap", display: "block" });
export const serif = (size: number, color = K.cream): React.CSSProperties => ({ fontFamily: SERIF, fontStyle: "italic", fontSize: size, color, letterSpacing: "-0.01em", lineHeight: 1, whiteSpace: "nowrap", display: "block" });
export const serifR = (size: number, color = K.cream): React.CSSProperties => ({ fontFamily: SERIF, fontSize: size, color, letterSpacing: "-0.01em", lineHeight: 1, whiteSpace: "nowrap", display: "block" });
export const caps = (size: number, color = K.cream): React.CSSProperties => ({ fontFamily: DISPLAY, fontWeight: 500, fontSize: size, color, letterSpacing: "0.32em", textTransform: "uppercase", whiteSpace: "nowrap", display: "block" });

/* ---------------- overlay: profile title on her face-cam ---------------- */

export const TitleOverlay: React.FC<{ at: number; kicker: string; title: string; out: number }> = ({ at: atSrc, kicker, title, out }) => {
  const at = useAt();
  const f = useCurrentFrame();
  const sh = p01(f, at(atSrc) - 4, at(atSrc) + 14, smooth) * (1 - p01(f, at(out), at(out) + 10, smooth));
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(8,7,6,.7) 0%, rgba(8,7,6,0) 26%)", opacity: sh }} />
      <Rise at={at(atSrc)} x={540} y={150} align="center" out={at(out)}>
        <span style={caps(22)}>{kicker}</span>
      </Rise>
      <Rise at={at(atSrc) + 5} x={540} y={192} align="center" out={at(out)}>
        <span style={serif(96)}>{title}</span>
      </Rise>
    </AbsoluteFill>
  );
};

/* ---------------- 1. gifts rising out of an envelope on velvet (reference "the designer") ---------------- */

type Gift = { at: number; img: string; w: number; name: string; sub?: Line[] };

export const CdEnvelope: React.FC<{ gifts: Gift[]; top: string; finale: Line }> = ({ gifts, top, finale }) => {
  const at = useAt();
  const f = useCurrentFrame();
  const enter = p01(f, 0, 22);
  const ew = 720;
  const eh = ew / AR.envelope;
  const ex = 540 - ew / 2;
  const ey = 830;
  const pocket = 0.415; // where the envelope body starts (fraction of its height)
  const lip = ey + eh * pocket;
  const fin = at(finale.at) - 3;
  return (
    <AbsoluteFill style={{ overflow: "hidden" }}>
      <Plate src="plate_velvet.jpg" />
      <div style={{ position: "absolute", inset: 0, translate: `0 ${(1 - enter) * 820}px` }}>
        <Img src={staticFile("img/candice/envelope.png")} style={{ position: "absolute", left: ex, top: ey, width: ew, clipPath: `inset(0 0 ${(1 - pocket) * 100}% 0)`, filter: "drop-shadow(0 30px 40px rgba(0,0,0,.5))" }} />
        {gifts.map((g, i) => {
          const h = g.w / AR[g.img];
          const next = gifts[i + 1] ? at(gifts[i + 1].at) - 7 : fin;
          return (
            <div key={i} style={{ position: "absolute", inset: 0, clipPath: `inset(0 0 ${1920 - lip - 34}px 0)` }}>
              <Obj id={`gift${i}`} src={`${g.img}.png`} at={at(g.at) - 4} dur={18} x={540 - g.w / 2} y={lip + 22 - h} w={g.w} from={[0, h + 60]} outTo={[0, h + 100]} rot={[i % 2 ? 5 : -5, i % 2 ? 2 : -2]} out={next} />
            </div>
          );
        })}
        <Img src={staticFile("img/candice/envelope.png")} style={{ position: "absolute", left: ex, top: ey, width: ew, clipPath: `inset(${pocket * 100}% 0 0 0)` }} />
      </div>
      <Rise at={at(gifts[0].at) - 3} x={150} y={170} rot={-7} out={fin}>
        <span style={caps(22)}>{top}</span>
      </Rise>
      {gifts.map((g, i) => {
        const o = gifts[i + 1] ? at(gifts[i + 1].at) - 5 : fin;
        return (
          <React.Fragment key={`n${i}`}>
            <Rise at={at(g.at) - 1} x={540} y={330} align="center" out={o}>
              <span style={serifR(76)}>{g.name}</span>
            </Rise>
            {(g.sub ?? []).map((s, k) => (
              <Rise key={k} at={at(s.at)} x={540} y={430 + k * 66} align="center" out={o}>
                <span style={serif(54)}>{s.text}</span>
              </Rise>
            ))}
          </React.Fragment>
        );
      })}
      <Rise at={at(finale.at)} x={540} y={420} align="center">
        <span style={serif(120)}>{finale.text}</span>
      </Rise>
    </AbsoluteFill>
  );
};

/* ---------------- 2. paper page: the pen writes; the quality of the pages ---------------- */

export const CdPage: React.FC<{ lead: Line; key1: [string, string]; keyAt: number; brands: Line[] }> = ({ lead, key1, keyAt, brands }) => {
  const at = useAt();
  const f = useCurrentFrame();
  const a0 = at(lead.at);
  const ink = p01(f, a0 + 8, at(keyAt) + 34, smooth);
  const path = "M 150 1180 C 220 1090, 270 1270, 340 1180 C 400 1100, 440 1240, 500 1175 C 570 1100, 610 1230, 670 1170 C 730 1110, 770 1210, 830 1165";
  const L = 1000;
  const nibX = interpolate(ink, [0, 1], [150, 830]);
  const nibY = 1175 + Math.sin(ink * Math.PI * 7) * 40;
  const penIn = p01(f, a0 - 2, a0 + 20);
  return (
    <AbsoluteFill style={{ overflow: "hidden" }}>
      <Plate src="plate_paper.jpg" drift={0.06} />
      <svg width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
        <path d={path} fill="none" stroke="#1F2B4D" strokeWidth={5} strokeLinecap="round" pathLength={L} strokeDasharray={L} strokeDashoffset={L * (1 - ink)} opacity={0.9} />
      </svg>
      {/* the pen: its nib rides the end of the stroke */}
      <div style={{ position: "absolute", left: nibX, top: nibY, opacity: penIn, translate: `${(1 - penIn) * 500}px ${(1 - penIn) * -420}px` }}>
        <Img src={staticFile("img/candice/pens.png")} style={{ position: "absolute", left: -40, top: -300, width: 640, rotate: "-32deg", transformOrigin: "6% 92%", filter: "drop-shadow(22px 36px 26px rgba(60,40,20,.32))" }} />
      </div>
      <Rise at={a0} x={110} y={290}>
        <span style={serifR(58, K.ink)}>{lead.text}</span>
      </Rise>
      <Rise at={at(keyAt)} x={100} y={360}>
        <span style={serif(118, K.ink)}>{key1[0]}</span>
      </Rise>
      <Rise at={at(keyAt) + 5} x={100} y={478}>
        <span style={serif(118, K.ink)}>{key1[1]}</span>
      </Rise>
      {brands.map((b, i) => (
        <React.Fragment key={i}>
          <Rise at={at(b.at)} x={112} y={1420 + i * 100}>
            <span style={caps(26, K.ink)}>{b.text}</span>
          </Rise>
          <div style={{ position: "absolute", left: 112, top: 1488 + i * 100, height: 1.5, width: 400 * p01(f, at(b.at), at(b.at) + 16), background: K.ink, opacity: 0.55 }} />
        </React.Fragment>
      ))}
    </AbsoluteFill>
  );
};

/* ---------------- 3. personalisation on linen: cover colour, charm, interior ---------------- */

export const CdConfig: React.FC<{ colors: number[]; charmAt: number; steps: Line[] }> = ({ colors, charmAt, steps }) => {
  const at = useAt();
  const f = useCurrentFrame();
  const looks = [
    { f: "", chip: "#F2622E" },
    { f: "hue-rotate(118deg) saturate(0.62) brightness(0.62)", chip: "#2F5A43" },
    { f: "hue-rotate(-18deg) saturate(0.7) brightness(0.42)", chip: "#5E1F25" },
    { f: "hue-rotate(190deg) saturate(0.55) brightness(0.55)", chip: "#22304C" },
  ];
  const nw = 640;
  const nh = nw / AR.notebook;
  const nx = 540 - nw / 2;
  const ny = 430;
  const enter = p01(f, 0, 24);
  const ch = at(charmAt) - 3;
  const swing = f >= ch ? Math.exp(-(f - ch) / 16) * Math.sin((f - ch) / 3.4) * 14 : 0;
  const cur = colors.reduce((k, c, i) => (f >= at(c) - 2 ? i : k), 0);
  return (
    <AbsoluteFill style={{ overflow: "hidden" }}>
      <Plate src="plate_linen.jpg" />
      <div style={{ position: "absolute", inset: 0, translate: `0 ${(1 - enter) * 160}px`, opacity: enter }}>
        <div style={{ position: "absolute", left: nx + 40, top: ny + nh - 40, width: nw - 80, height: 70, borderRadius: "50%", background: "rgba(60,40,20,.4)", filter: "blur(28px)" }} />
        {looks.map((l, k) => {
          if (k > 0 && f < at(colors[k]) - 2) return null;
          const i = k === 0 ? 1 : p01(f, at(colors[k]) - 2, at(colors[k]) + 9, smooth);
          return <Img key={k} src={staticFile("img/candice/notebook.png")} style={{ position: "absolute", left: nx, top: ny, width: nw, opacity: i, filter: `${l.f} drop-shadow(0 20px 18px rgba(60,40,20,.3))` }} />;
        })}
        <div style={{ position: "absolute", left: nx + nw - 150, top: ny - 90, width: 240, transformOrigin: "28% 6%", rotate: `${swing}deg`, translate: `0 ${(1 - p01(f, ch, ch + 16)) * -700}px`, opacity: f >= ch ? 1 : 0 }}>
          <Img src={staticFile("img/candice/keyring.png")} style={{ width: "100%", filter: "drop-shadow(0 18px 16px rgba(60,40,20,.4))" }} />
        </div>
      </div>
      <div style={{ position: "absolute", left: 0, right: 0, top: 980, display: "flex", justifyContent: "center", gap: 34 }}>
        {looks.map((l, k) => {
          const p = p01(f, 8 + k * 3, 24 + k * 3);
          const on = k === cur;
          return <div key={k} style={{ width: 60, height: 60, borderRadius: 30, background: `radial-gradient(circle at 35% 30%, ${l.chip}bb, ${l.chip})`, opacity: p, translate: `0 ${(1 - p) * 30}px`, boxShadow: on ? `0 0 0 5px #EFE6D8, 0 0 0 6.5px ${K.ink}` : "0 6px 12px rgba(60,40,20,.25)", scale: on ? "1.12" : "1" }} />;
        })}
      </div>
      {steps.map((s, k) => (
        <React.Fragment key={k}>
          <Rise at={at(s.at)} x={150} y={1232 + k * 104}>
            <span style={sans(28, K.ink, 500)}>{`0${k + 1}`}</span>
          </Rise>
          <Rise at={at(s.at) + 3} x={232} y={1208 + k * 104}>
            <span style={serif(68, K.ink)}>{s.text}</span>
          </Rise>
        </React.Fragment>
      ))}
    </AbsoluteFill>
  );
};

/* ---------------- 4. desk from above: tech pieces glide in, hairline call-outs ---------------- */

type Piece = { at: number; img: string; x: number; y: number; w: number; from: [number, number]; rot?: number; label?: Line; anchor: [number, number]; labelPos: [number, number] };

export const CdDesk: React.FC<{ lead: Line; key1: Line; pieces: Piece[]; note: Line & { pos: [number, number] } }> = ({ lead, key1, pieces, note }) => {
  const at = useAt();
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{ overflow: "hidden" }}>
      <Plate src="plate_desk.jpg" dark={0.1} />
      <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(8,7,6,.65) 0%, rgba(8,7,6,0) 26%)" }} />
      <Rise at={at(lead.at)} x={540} y={150} align="center">
        <span style={serifR(54)}>{lead.text}</span>
      </Rise>
      <Rise at={at(key1.at)} x={540} y={206} align="center">
        <span style={serif(126)}>{key1.text}</span>
      </Rise>
      {pieces.map((p, i) => (
        <Obj key={i} id={`pc${i}`} src={`${p.img}.png`} at={at(p.at) - 4} dur={22} x={p.x} y={p.y} w={p.w} from={p.from} rot={[p.from[0] > 0 ? 7 : -7, p.rot ?? 0]} shadow="drop-shadow(0 34px 30px rgba(0,0,0,.55)) drop-shadow(0 6px 6px rgba(0,0,0,.35))" />
      ))}
      <svg width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
        {pieces.map((p, i) => {
          if (!p.label || f < at(p.label.at) - 2) return null;
          const k = p01(f, at(p.label.at) - 2, at(p.label.at) + 12, smooth);
          const [ax, ay] = p.anchor;
          const [lx, ly] = p.labelPos;
          return (
            <g key={i}>
              <circle cx={ax} cy={ay} r={7 * k} fill={K.cream} />
              <line x1={ax} y1={ay} x2={ax + (lx - ax) * k} y2={ay + (ly - ay) * k} stroke={K.cream} strokeWidth={1.8} />
            </g>
          );
        })}
      </svg>
      {pieces.map((p, i) =>
        p.label ? (
          <Rise key={i} at={at(p.label.at) + 7} x={p.labelPos[0]} y={p.labelPos[1] - 62} align={p.labelPos[0] > 540 ? "right" : "left"}>
            <span style={serifR(58)}>{p.label.text}</span>
          </Rise>
        ) : null,
      )}
      <Rise at={at(note.at)} x={note.pos[0]} y={note.pos[1]} rot={-4}>
        <span style={serif(84, K.brass)}>{note.text}</span>
      </Rise>
    </AbsoluteFill>
  );
};

/* ---------------- 5. the hero piece in a gilded frame under a picture light ---------------- */

export const CdFrame: React.FC<{ img: string; lightAt: number; title: Line; key1: Line; brand: Line }> = ({ img, lightAt, title, key1, brand }) => {
  const at = useAt();
  const f = useCurrentFrame();
  const l = p01(f, at(lightAt) - 2, at(lightAt) + 16, smooth);
  const s = interpolate(f, [0, 90], [0.84, 0.88], clamp);
  const bw = 480;
  return (
    <AbsoluteFill style={{ overflow: "hidden", backgroundColor: "#070605" }}>
      <AbsoluteFill style={{ scale: String(s), transformOrigin: "50% 14%" }}>
        <Plate src="plate_frame.jpg" drift={0} />
        <div style={{ position: "absolute", left: 200, top: 580, width: 680, height: 900, overflow: "hidden" }}>
          <div style={{ position: "absolute", inset: 0, background: "radial-gradient(60% 50% at 50% 25%, rgba(255,226,170,.25), rgba(0,0,0,0) 70%)", opacity: l }} />
          <Obj id="hero" src={`${img}.png`} at={at(lightAt) + 3} dur={26} x={340 - bw / 2} y={860 - bw / AR[img] - 60} w={bw} from={[0, 240]} shadow="drop-shadow(0 30px 30px rgba(0,0,0,.5))" />
        </div>
        <AbsoluteFill style={{ background: "#000", opacity: 0.6 * (1 - l) }} />
      </AbsoluteFill>
      <AbsoluteFill style={{ boxShadow: "inset 0 0 140px 90px #070605" }} />
      <Rise at={at(title.at)} x={540} y={1560} align="center">
        <span style={serifR(52)}>{title.text}</span>
      </Rise>
      <Rise at={at(key1.at)} x={540} y={1616} align="center">
        <span style={serif(92)}>{key1.text}</span>
      </Rise>
      <Rise at={at(brand.at)} x={540} y={1730} align="center">
        <span style={caps(24, K.brass)}>{brand.text}</span>
      </Rise>
    </AbsoluteFill>
  );
};

/* ---------------- overlay on the CTA: a quiet comment field ---------------- */

export const CommentCTA: React.FC<{ at: number; word: Line }> = ({ at: atSrc, word }) => {
  const at = useAt();
  const f = useCurrentFrame();
  const p = p01(f, at(atSrc), at(atSrc) + 18);
  const typed = Math.floor(interpolate(f, [at(word.at), at(word.at) + 10], [0, word.text.length], clamp));
  const sent = p01(f, at(word.at) + 14, at(word.at) + 24);
  return (
    <div style={{ position: "absolute", left: 130, right: 130, top: 1480, opacity: p, translate: `0 ${(1 - p) * 40}px` }}>
      <div style={{ display: "flex", alignItems: "center", gap: 18, padding: "14px 16px 14px 30px", borderRadius: 60, background: "rgba(20,18,16,.5)", border: "1px solid rgba(244,239,230,.35)", backdropFilter: "blur(14px)" }}>
        <div style={{ flex: 1, ...sans(36, typed ? K.cream : "rgba(244,239,230,.6)") }}>{typed ? word.text.slice(0, typed) : "Ajouter un commentaire…"}</div>
        <div style={{ width: 56, height: 56, borderRadius: 28, background: sent ? K.cream : "rgba(244,239,230,.22)", display: "flex", alignItems: "center", justifyContent: "center" }}>
          <svg width={24} height={24} viewBox="0 0 24 24"><path d="M5 12h12M12 6l6 6-6 6" fill="none" stroke={sent ? K.ink : K.cream} strokeWidth={2.2} strokeLinecap="round" strokeLinejoin="round" /></svg>
        </div>
      </div>
    </div>
  );
};

/* ---------------- hook: editorial title on her face-cam (she stays untouched) ---------------- */

export const HookTitle: React.FC<{ kicker: Line; title: Line[]; out: number }> = ({ kicker, title, out }) => {
  const at = useAt();
  const f = useCurrentFrame();
  const sh = p01(f, at(kicker.at) - 2, at(kicker.at) + 16, smooth) * (1 - p01(f, at(out), at(out) + 8, smooth));
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(8,7,6,.62) 0%, rgba(8,7,6,0) 30%)", opacity: sh }} />
      <Rise at={at(kicker.at)} x={540} y={150} align="center" out={at(out)}>
        <span style={caps(22)}>{kicker.text}</span>
      </Rise>
      <div style={{ position: "absolute", left: 0, right: 0, top: 196, display: "flex", justifyContent: "center", gap: 22 }}>
        {title.map((w, i) => (
          <div key={i} style={{ position: "relative", width: "auto" }}>
            <Rise at={at(w.at)} x={0} y={0} out={at(out)}>
              <span style={i === title.length - 1 ? serif(112) : serifR(112)}>{w.text}</span>
            </Rise>
            <span style={{ ...serifR(112), visibility: "hidden" }}>{w.text}</span>
          </div>
        ))}
      </div>
    </AbsoluteFill>
  );
};

/* ---------------- profile insert: one strong still life, slow push, the profile name ---------------- */

export const CdProfile: React.FC<{ plate: string; kicker: string; name: Line }> = ({ plate, kicker, name }) => {
  const at = useAt();
  const f = useCurrentFrame();
  const s = interpolate(f, [0, 40], [1.14, 1.04], { ...clamp, easing: expo });
  return (
    <AbsoluteFill style={{ overflow: "hidden", backgroundColor: "#070605" }}>
      <AbsoluteFill style={{ scale: String(s) }}>
        <Img src={staticFile(`img/candice/${plate}`)} style={{ width: "100%", height: "100%", objectFit: "cover" }} />
      </AbsoluteFill>
      <AbsoluteFill style={{ background: "radial-gradient(90% 60% at 50% 50%, rgba(0,0,0,.05) 30%, rgba(0,0,0,.55) 100%)" }} />
      <Rise at={at(name.at) - 2} x={540} y={790} align="center">
        <span style={caps(22)}>{kicker}</span>
      </Rise>
      <Rise at={at(name.at)} x={540} y={834} align="center">
        <span style={serif(150)}>{name.text}</span>
      </Rise>
    </AbsoluteFill>
  );
};
