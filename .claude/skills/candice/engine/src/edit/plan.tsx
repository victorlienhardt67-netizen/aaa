import React from "react";
import words from "./words.json";
import type { Plan } from "../Reel";
import * as S from "./scenes";

export const PLAN: Plan = {
  words,
  end: 4, // seconds, length of public/media/cut.mp4
  face: { x: 500, y: 760 }, // centre of her face, anchor of the zooms
  scenes: [
    { kind: "fc", from: 0, behind: <S.Hook />, zooms: [{ at: 0, scale: 1 }, { at: 0.03, scale: 1.05, push: 50 }], caps: [{ from: 0, big: "*Bonjour*" }] },
    { kind: "md", from: 2, node: <S.Exemple /> },
    { kind: "fc", from: 3, zooms: [{ at: 3, scale: 1.08 }], caps: [] },
  ],
};
