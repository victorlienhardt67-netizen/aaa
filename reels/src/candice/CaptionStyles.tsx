/** Caption style proposals for Candice, on a real frame of her hook (stills for review). */
import React from "react";
import { AbsoluteFill, Img, staticFile } from "remotion";

const shadow = "0 2px 18px rgba(0,0,0,.35)";
const cream = "#F6F2EA";

const Frame: React.FC<{ children: React.ReactNode }> = ({ children }) => (
  <AbsoluteFill style={{ backgroundColor: "#000", overflow: "hidden" }}>
    <Img src={staticFile("img/candice/frame_hook.jpg")} style={{ width: "100%", height: "100%", objectFit: "cover", scale: "1.25", transformOrigin: "50% 32%" }} />
    <AbsoluteFill style={{ display: "flex", alignItems: "center", justifyContent: "flex-start", flexDirection: "column", paddingTop: 1180 }}>{children}</AbsoluteFill>
  </AbsoluteFill>
);

const A = () => (
  <Frame>
    <div style={{ fontFamily: "InstrumentSerif", fontSize: 78, color: cream, textShadow: shadow, letterSpacing: "-0.01em" }}>
      et je te dis quoi <span style={{ fontStyle: "italic" }}>offrir.</span>
    </div>
  </Frame>
);
const B = () => (
  <Frame>
    <div style={{ fontFamily: "InterTight", fontWeight: 400, fontSize: 46, color: cream, textShadow: shadow, letterSpacing: "-0.02em" }}>
      et je te dis quoi <span style={{ fontFamily: "InstrumentSerif", fontStyle: "italic", fontSize: 62, letterSpacing: 0 }}>offrir.</span>
    </div>
  </Frame>
);
const C = () => (
  <Frame>
    <div style={{ textAlign: "center", textShadow: shadow }}>
      <div style={{ fontFamily: "Manrope", fontWeight: 600, fontSize: 28, letterSpacing: "0.22em", color: cream }}>ET JE TE DIS QUOI</div>
      <div style={{ fontFamily: "InstrumentSerif", fontStyle: "italic", fontSize: 96, color: cream, lineHeight: 1, marginTop: 4 }}>offrir.</div>
    </div>
  </Frame>
);
const D = () => (
  <Frame>
    <div style={{ fontFamily: "DMSans", fontWeight: 500, fontSize: 50, color: cream, textShadow: shadow, letterSpacing: "-0.015em" }}>
      et je te dis quoi <span style={{ borderBottom: "2.5px solid #C8A96A", paddingBottom: 2 }}>offrir.</span>
    </div>
  </Frame>
);
const E = () => (
  <Frame>
    <div style={{ fontFamily: "Cormorant", fontWeight: 500, fontSize: 74, color: cream, textShadow: shadow }}>
      et je te dis quoi <span style={{ fontStyle: "italic", fontWeight: 600 }}>offrir.</span>
    </div>
  </Frame>
);

export const CAPTION_STILLS = [
  { id: "CapStyleA", c: A, h: 1920 },
  { id: "CapStyleB", c: B, h: 1920 },
  { id: "CapStyleC", c: C, h: 1920 },
  { id: "CapStyleD", c: D, h: 1920 },
  { id: "CapStyleE", c: E, h: 1920 },
];
