/**
 * Candice 02 — "3 icônes mode de série". Source = her already-edited reel, captions and opening banner
 * removed (tools/clean_candice02.py). The voice is untouched: one continuous keep, so source time = output time.
 */
import React from "react";
import words from "./candice02.words.json";
import type { Keep, Word } from "./cut";
import type { Scene } from "./scene";
import type { ReelConfig } from "../Reel";
import * as S from "../candice/Scenes02";

const WORDS = words as Word[];
const END = 82.45;
const KEEPS: Keep[] = [{ srcIn: 0, srcOut: END, outFrom: 0, len: Math.round(END * 30), srcInFrame: 0 }];

const SCENES: Scene[] = [
  { kind: "fc", capY: 1330, from: 0, behind: <S.HookTrio />, zooms: [{ at: 0, scale: 1.0 }, { at: 0.03, scale: 1.05, push: 56 }],
    caps: [{ from: 0, big: "Les trois hommes de série" }, { from: 0.96, big: "qui ont *tout* *compris*" }, { from: 1.6, big: "au *style.*" }] },
  { kind: "md", from: 2.0, node: <S.EddieIntro /> },
  { kind: "fc", capY: 1330, from: 3.32, behind: <S.NameWall />, zooms: [{ at: 3.32, scale: 1.02 }], caps: [{ from: 3.36, big: "On ne cesse d'en *entendre* *parler.*" }] },
  { kind: "md", from: 4.86, node: <S.ChicPhoto /> },
  { kind: "md", from: 8.27, node: <S.Wardrobe /> },
  { kind: "fc", capY: 1330, from: 12.2, zooms: [{ at: 12.2, scale: 1.06 }], caps: [{ from: 12.24, big: "on est clairement sur" }] },
  { kind: "md", from: 13.0, node: <S.Apogee /> },
  { kind: "fc", capY: 1330, from: 14.74, behind: <S.Prints />, zooms: [{ at: 14.74, scale: 1.1 }, { at: 15.8, scale: 1.0, push: 22 }],
    caps: [{ from: 14.72, big: "extrêmement bien *revisité.*" }, { from: 15.84, big: "Il est à la fois *casual,*" }, { from: 16.96, big: "*décontracté,*" }, { from: 17.76, big: "et en même temps" }] },
  { kind: "md", from: 18.46, node: <S.Cover /> },
  { kind: "fc", capY: 1330, from: 20.92, behind: <S.OrbitBehind />, zooms: [{ at: 20.92, scale: 1.08 }, { at: 22.35, scale: 1.0, push: 16 }],
    caps: [{ from: 20.88, big: "qu'il incarne à *merveille.*" }, { from: 22.4, big: "Je dirais pas que les *vêtements*" }, { from: 23.28, big: "font *tout,*" }, { from: 23.76, big: "mais une *bonne* *partie*" }, { from: 24.48, big: "quand même," }, { from: 24.88, big: "son *secret.*" }, { from: 25.6, big: "Un, il n'en fait" }, { from: 26.48, big: "*jamais* *trop.*" }] },
  { kind: "md", from: 26.97, node: <S.Colorimetry /> },
  { kind: "md", from: 29.56, node: <S.CarmyIntro /> },
  { kind: "fc", capY: 1330, from: 30.78, zooms: [{ at: 30.78, scale: 1.0 }, { at: 30.8, scale: 1.09, push: 46 }], caps: [{ from: 30.8, big: "C'est un petit peu plus *niche.*" }, { from: 31.76, big: "Pour le coup, de son côté" }] },
  { kind: "md", from: 32.46, node: <S.LessIsTee /> },
  { kind: "fc", capY: 1330, from: 34.22, zooms: [{ at: 34.22, scale: 1.1 }, { at: 35.82, scale: 1.02, push: 14 }],
    caps: [{ from: 34.24, big: "mais c'est pas pour autant moins *réfléchi.*" }, { from: 35.84, big: "Il a un *uniforme*" }, { from: 36.64, big: "qu'il porte souvent" }] },
  { kind: "md", from: 37.26, node: <S.Underneath /> },
  { kind: "fc", capY: 1330, from: 38.54, zooms: [{ at: 38.54, scale: 1.12 }], caps: [{ from: 38.56, big: "Ça se *compose*" }] },
  { kind: "md", from: 39.16, node: <S.FlatLay /> },
  { kind: "fc", capY: 1330, from: 42.26, zooms: [{ at: 42.26, scale: 1.06 }, { at: 42.7, scale: 1.16, push: 8 }], caps: [{ from: 42.32, big: "Et *c'est* *tout.*" }] },
  { kind: "md", from: 43.12, node: <S.EveryMorning /> },
  { kind: "md", from: 46.28, node: <S.Assume /> },
  { kind: "fc", capY: 1330, from: 47.48, behind: <S.Rail />, zooms: [{ at: 47.48, scale: 1.1 }, { at: 48.96, scale: 1.0, push: 24 }, { at: 51.34, scale: 1.07, push: 60 }],
    caps: [{ from: 47.52, big: "Ça fait vraiment partie de son *identité.*" }, { from: 49.04, big: "C'est pas un *manque* de style," }, { from: 50.16, big: "c'est vraiment un *uniforme.*" }, { from: 51.36, big: "On retourne à quelque chose" }, { from: 52.48, big: "d'un petit peu plus *élaboré,*" }] },
  { kind: "md", from: 53.72, node: <S.KendallIntro /> },
  { kind: "fc", capY: 1330, from: 55.7, zooms: [{ at: 55.7, scale: 1.02 }, { at: 56.5, scale: 1.12, push: 34 }],
    caps: [{ from: 55.68, big: "Et c'est pas le *personnage*" }, { from: 56.48, big: "le plus facile à *commenter*" }, { from: 57.6, big: "parce que pour le coup," }] },
  { kind: "md", from: 58.24, node: <S.Slats /> },
  { kind: "fc", capY: 1330, from: 59.36, extra: <S.Spoiler />, zooms: [{ at: 59.36, scale: 1.0 }, { at: 61.1, scale: 1.08, push: 20 }],
    caps: [{ from: 59.36, big: "Je vous *spoile* pas," }, { from: 60.08, big: "je vous laisse *regarder* la série" }, { from: 61.12, big: "si vous l'avez pas encore fait." }] },
  { kind: "md", from: 62.04, node: <S.Quiet /> },
  { kind: "md", from: 64.8, node: <S.PushOut /> },
  { kind: "md", from: 68.0, node: <S.Iris /> },
  { kind: "md", from: 71.12, node: <S.MutedColumns /> },
  { kind: "md", from: 72.4, node: <S.Fan /> },
  { kind: "fc", capY: 1330, from: 75.42, zooms: [{ at: 75.42, scale: 1.06 }], caps: [{ from: 75.36, big: "Mais pour le coup," }, { from: 75.92, big: "il y a vraiment de la" }] },
  { kind: "md", from: 76.36, node: <S.CloseUp /> },
  { kind: "fc", capY: 1330, from: 78.46, zooms: [{ at: 78.46, scale: 1.0 }, { at: 78.5, scale: 1.14, push: 50 }], caps: [{ from: 78.48, big: "C'est le *luxe*" }, { from: 79.36, big: "qui ne *crie* *pas,*" }] },
  { kind: "md", from: 80.22, node: <S.Loud /> },
  { kind: "fc", capY: 1330, from: 81.04, extra: <S.Vote />, zooms: [{ at: 81.04, scale: 1.0 }], caps: [{ from: 81.04, big: "Et toi, tu préférais" }, { from: 81.76, big: "le style *duquel?*" }] },
];

export const CANDICE02: ReelConfig = {
  src: "media/candice02_edit.mp4",
  words: WORDS,
  keeps: KEEPS,
  scenes: SCENES,
  face: { x: 500, y: 760 },
  flow: true,
  softShade: true,
  music: { src: "audio/candice02_music.wav", volume: 0.17 },
  sfx: [
    { at: 0.02, src: "swish", volume: 0.32 },
    { at: 1.98, src: "swish2", volume: 0.22 },
    { at: 9.5, src: "swish", volume: 0.16 },
    { at: 10.55, src: "swish2", volume: 0.14 },
    { at: 11.2, src: "swish", volume: 0.16 },
    { at: 16.35, src: "paper", volume: 0.28 },
    { at: 16.95, src: "paper", volume: 0.24 },
    { at: 29.5, src: "swish2", volume: 0.24 },
    { at: 39.36, src: "thud", volume: 0.22 },
    { at: 41.04, src: "thud", volume: 0.2 },
    ...[1, 2, 3, 4, 5, 6].map((i) => ({ at: 43.2 + (i * 2.15) / 7, src: "tick", volume: 0.2 })),
    { at: 46.28, src: "shutter", volume: 0.34 },
    { at: 50.1, src: "swish", volume: 0.18 },
    { at: 53.9, src: "swish2", volume: 0.2 },
    { at: 66.6, src: "swish", volume: 0.22 },
    { at: 72.55, src: "paper", volume: 0.2 },
    { at: 80.22, src: "thud", volume: 0.28 },
    { at: 81.1, src: "tick", volume: 0.18 }, { at: 81.36, src: "tick", volume: 0.18 }, { at: 81.62, src: "tick", volume: 0.18 },
  ],
  capTheme: { bigFont: "InstrumentSerif", bigWeight: 400, bigSpacing: "-0.01em", smallFont: "InstrumentSerif", accent: "#E0472B", mode: "line", emFont: "InstrumentSerif", lineSize: 98, emScale: 1.14, color: "#FFFBF2", shadow: "0 2px 5px rgba(20,12,6,.55), 0 4px 30px rgba(20,12,6,.6)" },
};
