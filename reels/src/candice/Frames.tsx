/**
 * Candice — style frames (stills) to show the proposed fashion DA before any real edit:
 * gallery off-white grounds, tight lowercase grotesk + editorial serif, the garment as hero,
 * hairline call-outs, no accent colour (colour comes from the clothes).
 */
import React from "react";
import { AbsoluteFill, Img, staticFile } from "remotion";

const DISPLAY = "CDisplay";
const SERIF = "CSerif";
const INK = "#141414";
const GALLERY = "#EEEDEA";
const PAPER = "#F4F2ED";

const Grain: React.FC<{ id: string; o?: number }> = ({ id, o = 0.12 }) => (
  <svg width={1080} height={1920} style={{ position: "absolute", inset: 0, opacity: o, mixBlendMode: "multiply" }}>
    <filter id={id}>
      <feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves={2} seed={4} />
      <feColorMatrix type="saturate" values="0" />
    </filter>
    <rect width={1080} height={1920} filter={`url(#${id})`} />
  </svg>
);

const Piece: React.FC<{ src: string; x: number; y: number; w: number; rot?: number; shadow?: number }> = ({ src, x, y, w, rot = 0, shadow = 0.18 }) => (
  <Img
    src={staticFile(`img/candice/${src}.png`)}
    style={{ position: "absolute", left: x, top: y, width: w, rotate: `${rot}deg`, filter: `drop-shadow(0 24px 28px rgba(0,0,0,${shadow}))` }}
  />
);

/** Rotating circular text badge (static here). */
const Badge: React.FC<{ x: number; y: number; r?: number; text: string }> = ({ x, y, r = 46, text }) => (
  <svg width={r * 2 + 20} height={r * 2 + 20} style={{ position: "absolute", left: x - r - 10, top: y - r - 10 }}>
    <defs>
      <path id="badge" d={`M ${r + 10} ${r + 10} m -${r} 0 a ${r} ${r} 0 1 1 ${r * 2} 0 a ${r} ${r} 0 1 1 -${r * 2} 0`} />
    </defs>
    <text fontFamily={DISPLAY} fontWeight={500} fontSize={15} letterSpacing={3} fill={INK}>
      <textPath href="#badge">{text}</textPath>
    </text>
  </svg>
);

const Label: React.FC<{ x: number; y: number; children: React.ReactNode; size?: number; align?: "left" | "right" }> = ({ x, y, children, size = 34, align = "left" }) => (
  <div style={{ position: "absolute", left: align === "left" ? x : undefined, right: align === "right" ? 1080 - x : undefined, top: y, fontFamily: DISPLAY, fontWeight: 300, fontSize: size, letterSpacing: "-0.01em", color: INK, whiteSpace: "nowrap" }}>
    {children}
  </div>
);

/* 1 — split title around the garment (from the "morph / effect" reference) */
const SplitTitle: React.FC = () => (
  <AbsoluteFill style={{ backgroundColor: GALLERY }}>
    <Grain id="g1" />
    <Label x={70} y={110}>tenues ↘</Label>
    <Badge x={990} y={130} text="CANDICE · STYLE · CANDICE · STYLE · " />
    <div style={{ position: "absolute", left: 62, top: 210, fontFamily: DISPLAY, fontWeight: 500, fontSize: 250, letterSpacing: "-0.065em", lineHeight: 1, color: INK }}>look</div>
    <Piece src="blazer" x={150} y={470} w={780} />
    <div style={{ position: "absolute", right: 62, top: 1450, fontFamily: DISPLAY, fontWeight: 500, fontSize: 250, letterSpacing: "-0.065em", lineHeight: 1, color: INK }}>bureau</div>
    <Label x={70} y={1790} size={30}>01 / le blazer camel</Label>
  </AbsoluteFill>
);

/* 2 — "moment" sheet: occasion + time, pieces with hairline call-outs */
const Moment: React.FC = () => {
  const items = [
    { n: "01", t: "blazer en laine camel", ax: 470, ay: 560 },
    { n: "02", t: "pantalon droit écru", ax: 430, ay: 1080 },
    { n: "03", t: "mocassins cuir noir", ax: 470, ay: 1520 },
    { n: "04", t: "sac chocolat", ax: 840, ay: 1330 },
  ];
  return (
    <AbsoluteFill style={{ backgroundColor: PAPER }}>
      <Grain id="g2" />
      <Label x={70} y={110} size={30}>le moment</Label>
      <div style={{ position: "absolute", left: 66, top: 150, fontFamily: SERIF, fontStyle: "italic", fontSize: 120, letterSpacing: "-0.02em", color: INK }}>Rendez-vous pro</div>
      <div style={{ position: "absolute", right: 70, top: 112, fontFamily: DISPLAY, fontWeight: 300, fontSize: 34, color: INK }}>09:00</div>
      <div style={{ position: "absolute", left: 70, right: 70, top: 320, height: 1.5, background: INK, opacity: 0.7 }} />
      <Piece src="blazer" x={60} y={380} w={560} />
      <Piece src="pants" x={140} y={860} w={420} />
      <Piece src="loafers" x={170} y={1440} w={380} />
      <Piece src="bag" x={680} y={1180} w={330} />
      <svg width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
        {items.map((it, i) => {
          const ly = 470 + i * 80;
          return (
            <g key={i} stroke={INK} strokeWidth={1.5} fill="none">
              <circle cx={it.ax} cy={it.ay} r={6} fill={INK} />
              <polyline points={`${it.ax},${it.ay} ${it.ax + 60},${ly + 22} 690,${ly + 22}`} opacity={0.8} />
            </g>
          );
        })}
      </svg>
      {items.map((it, i) => (
        <div key={i} style={{ position: "absolute", left: 700, top: 470 + i * 80, display: "flex", gap: 16, fontFamily: DISPLAY, fontSize: 30, color: INK, whiteSpace: "nowrap" }}>
          <span style={{ fontWeight: 500 }}>{it.n}</span>
          <span style={{ fontWeight: 300 }}>{it.t}</span>
        </div>
      ))}
    </AbsoluteFill>
  );
};

/* 3 — flat lay of the full outfit */
const FlatLay: React.FC = () => (
  <AbsoluteFill style={{ backgroundColor: "#E9E6DF" }}>
    <AbsoluteFill style={{ background: "radial-gradient(70% 50% at 35% 25%, rgba(255,255,255,.55), rgba(255,255,255,0) 70%)" }} />
    <Grain id="g3" o={0.16} />
    <Piece src="blazer" x={90} y={170} w={600} rot={-4} shadow={0.22} />
    <Piece src="bag" x={680} y={260} w={330} rot={6} shadow={0.22} />
    <Piece src="pants" x={520} y={760} w={460} rot={3} shadow={0.22} />
    <Piece src="loafers" x={90} y={1020} w={400} rot={-8} shadow={0.22} />
    {[
      { n: "01", x: 110, y: 150 },
      { n: "02", x: 960, y: 740 },
      { n: "03", x: 110, y: 990 },
      { n: "04", x: 960, y: 240 },
    ].map((l) => (
      <Label key={l.n} x={l.x} y={l.y} size={26}>{l.n}</Label>
    ))}
    <div style={{ position: "absolute", left: 70, top: 1560, fontFamily: SERIF, fontStyle: "italic", fontSize: 110, letterSpacing: "-0.02em", color: INK, lineHeight: 1 }}>le look</div>
    <div style={{ position: "absolute", left: 70, top: 1680, fontFamily: DISPLAY, fontWeight: 500, fontSize: 110, letterSpacing: "-0.06em", color: INK, lineHeight: 1 }}>du lundi</div>
    <Label x={1010} y={1790} size={28} align="right">4 pièces</Label>
  </AbsoluteFill>
);

/* 4 — catalogue spread (2-D take on the lookbook reference) */
const Catalogue: React.FC = () => (
  <AbsoluteFill style={{ background: "linear-gradient(180deg,#8a6a4e,#5e4532)" }}>
    <svg width={1080} height={1920} style={{ position: "absolute", inset: 0, opacity: 0.35, mixBlendMode: "multiply" }}>
      <filter id="wood">
        <feTurbulence type="fractalNoise" baseFrequency="0.004 0.12" numOctaves={3} seed={11} />
        <feColorMatrix type="saturate" values="0" />
      </filter>
      <rect width={1080} height={1920} filter="url(#wood)" />
    </svg>
    {/* open book */}
    <div style={{ position: "absolute", left: 40, top: 300, width: 1000, height: 1320, background: "#F6F3EC", boxShadow: "0 50px 90px rgba(0,0,0,.45)", rotate: "-2deg" }}>
      <div style={{ position: "absolute", left: "50%", top: 0, bottom: 0, width: 80, translate: "-50% 0", background: "linear-gradient(90deg, rgba(0,0,0,0), rgba(0,0,0,.16) 50%, rgba(0,0,0,0))" }} />
      {/* left page */}
      <div style={{ position: "absolute", left: 50, top: 50, fontFamily: DISPLAY, fontWeight: 500, fontSize: 26, letterSpacing: "0.18em", color: INK }}>LOOK 01</div>
      <div style={{ position: "absolute", left: 50, top: 90, fontFamily: SERIF, fontStyle: "italic", fontSize: 56, color: INK }}>Rendez-vous pro</div>
      <svg width={420} height={520} style={{ position: "absolute", left: 40, top: 220 }} fill="none" stroke={INK} strokeWidth={2}>
        {/* technical flat of a blazer */}
        <path d="M150 40 L210 20 L270 40 L330 70 L360 240 L340 250 L320 140 L320 470 L100 470 L100 140 L80 250 L60 240 L90 70 Z" />
        <path d="M150 40 L210 200 L270 40" />
        <path d="M210 200 L210 470" strokeDasharray="6 6" />
        <circle cx={222} cy={290} r={6} />
        <circle cx={222} cy={360} r={6} />
        <path d="M120 330 L180 330 M240 330 L300 330" />
      </svg>
      <div style={{ position: "absolute", left: 50, top: 800, display: "flex", gap: 22 }}>
        {[
          { c: "#B88B5E", t: "laine camel" },
          { c: "#ECE5D6", t: "laine écru" },
          { c: "#1A1A1A", t: "cuir noir" },
        ].map((s) => (
          <div key={s.t} style={{ width: 120 }}>
            <div style={{ width: 120, height: 120, background: s.c, boxShadow: "0 4px 10px rgba(0,0,0,.15)", clipPath: "polygon(0 4%, 4% 0, 8% 4%, 12% 0, 16% 4%, 20% 0, 24% 4%, 28% 0, 32% 4%, 36% 0, 40% 4%, 44% 0, 48% 4%, 52% 0, 56% 4%, 60% 0, 64% 4%, 68% 0, 72% 4%, 76% 0, 80% 4%, 84% 0, 88% 4%, 92% 0, 96% 4%, 100% 0, 100% 100%, 0 100%)" }} />
            <div style={{ marginTop: 10, fontFamily: DISPLAY, fontWeight: 300, fontSize: 20, color: INK }}>{s.t}</div>
          </div>
        ))}
      </div>
      <div style={{ position: "absolute", left: 50, bottom: 40, fontFamily: DISPLAY, fontWeight: 300, fontSize: 20, color: INK }}>02</div>
      {/* right page */}
      <Piece src="blazer" x={540} y={180} w={420} shadow={0.2} />
      <Piece src="pants" x={600} y={720} w={300} shadow={0.2} />
      <div style={{ position: "absolute", right: 50, bottom: 40, fontFamily: DISPLAY, fontWeight: 300, fontSize: 20, color: INK }}>03</div>
    </div>
    <div style={{ position: "absolute", left: 70, top: 120, fontFamily: DISPLAY, fontWeight: 300, fontSize: 30, color: "#F4F2ED" }}>le catalogue ↘</div>
  </AbsoluteFill>
);

/* 5 — full-screen text insert (serif + grotesk) */
const Insert: React.FC = () => (
  <AbsoluteFill style={{ backgroundColor: GALLERY }}>
    <Grain id="g5" />
    <Label x={70} y={110} size={30}>la règle ↘</Label>
    <div style={{ position: "absolute", left: 70, right: 70, top: 640, fontFamily: DISPLAY, fontWeight: 500, fontSize: 118, letterSpacing: "-0.055em", lineHeight: 1.02, color: INK }}>
      une seule pièce <span style={{ fontFamily: SERIF, fontStyle: "italic", fontWeight: 400, letterSpacing: "-0.02em" }}>forte</span>, le reste en neutre.
    </div>
    <Piece src="blazer" x={720} y={1300} w={280} rot={-5} />
    <div style={{ position: "absolute", left: 70, top: 1820, width: 120, height: 1.5, background: INK }} />
  </AbsoluteFill>
);

export const CANDICE_STILLS = [
  { id: "Candice01-Titre", c: SplitTitle },
  { id: "Candice02-Moment", c: Moment },
  { id: "Candice03-MiseAPlat", c: FlatLay },
  { id: "Candice04-Catalogue", c: Catalogue },
  { id: "Candice05-Insert", c: Insert },
];
