/** Scenes of THIS video. One exported component = one idea = used once. See references/exemple-scenes.tsx for the expected level. */
import React from "react";
import { AbsoluteFill } from "remotion";
import { Behind, T } from "../kit";

export const Hook: React.FC = () => (
  <Behind from={0} to={1.9}>
    <T at={0.1} x={540} y={170} size={300} align="center">Bonjour</T>
  </Behind>
);
export const Exemple: React.FC = () => (
  <AbsoluteFill style={{ background: "#D8C9AE" }}>
    <T at={2.1} x={540} y={700} size={300} it align="center" color="#1C1613">exemple</T>
  </AbsoluteFill>
);
