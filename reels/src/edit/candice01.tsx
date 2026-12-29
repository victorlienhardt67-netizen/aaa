/**
 * Candice 01 — "Dis-moi qui il est et je te dis quoi offrir : l'entrepreneur". Test edit on her
 * already-edited 16:9 reel: burned-in captions removed (clean_subs.py), centre 9:16 crop. Her own
 * product collages are replaced by our scenes. Word timings read from her burned-in captions.
 * Plan in SOURCE seconds.
 */
import React from "react";
import words from "./candice01.words.json";
import { computeKeeps, Word } from "./cut";
import type { Scene } from "./scene";
import type { ReelConfig } from "../Reel";
import { CdConfig, CdDesk, CdEnvelope, CdFrame, CdPage, CommentCTA, TitleOverlay } from "../candice/Scenes";

const WORDS = words as Word[];
const KEEPS = computeKeeps(WORDS, { start: 0.3, end: 36.85 });

const SCENES: Scene[] = [
  {
    kind: "fc",
    from: 0.3,
    zooms: [{ at: 0.3, scale: 1.2 }, { at: 1.0, scale: 1.3, push: 40 }],
    caps: [
      { from: 0.45, big: "Dis-moi qui il est" },
      { from: 1.1, big: "et je te dis quoi *offrir.*" },
    ],
  },
  {
    kind: "fc",
    from: 2.45,
    zooms: [{ at: 2.45, scale: 1.36 }, { at: 6.45, scale: 1.24 }],
    caps: [
      { from: 3.33, big: "dès qu'il a besoin de quelque chose," },
      { from: 4.67, big: "il se l'achète," },
      { from: 5.5, big: "donc tu trouves *jamais* d'idée." },
    ],
    extra: <TitleOverlay at={2.5} kicker="profil n°01" title="L'entrepreneur" out={6.3} />,
  },
  {
    kind: "fc",
    from: 6.45,
    zooms: [{ at: 6.45, scale: 1.2 }, { at: 6.5, scale: 1.42, push: 8 }],
    caps: [{ from: 6.5, big: "*Prêt ?*" }],
  },
  {
    kind: "md",
    from: 7.0,
    node: (
      <CdEnvelope
        top="idées cadeaux"
        gifts={[
          { at: 7.2, img: "tracker", w: 470, name: "Un AirTag" },
          { at: 7.8, img: "pens", w: 640, name: "Un crayon design", sub: [{ at: 8.75, text: "Pininfarina" }, { at: 9.8, text: "Caran d'Ache" }] },
          { at: 10.6, img: "notebook", w: 560, name: "Un carnet" },
          { at: 11.33, img: "keyring", w: 420, name: "Un porte-clé" },
        ]}
        finale={{ at: 11.6, text: "personnalisé." }}
      />
    ),
  },
  {
    kind: "md",
    from: 12.28,
    node: (
      <CdPage
        lead={{ at: 12.33, text: "Le plus important," }}
        key1={["la qualité", "des pages."]}
        keyAt={13.25}
        brands={[
          { at: 14.3, text: "Montblanc" },
          { at: 16.3, text: "Louise Carmen" },
        ]}
      />
    ),
  },
  {
    kind: "fc",
    from: 16.8,
    zooms: [{ at: 16.8, scale: 1.2 }, { at: 17.5, scale: 1.3, push: 18 }],
    caps: [{ from: 16.83, big: "Et là, tu peux tout *personnaliser.*" }],
  },
  {
    kind: "md",
    from: 18.15,
    node: (
      <CdConfig
        colors={[18.2, 18.45, 18.9, 19.3]}
        charmAt={19.9}
        steps={[
          { at: 18.45, text: "la couleur" },
          { at: 19.9, text: "le petit charm" },
          { at: 22.1, text: "l'intérieur" },
        ]}
      />
    ),
  },
  {
    kind: "fc",
    from: 23.7,
    zooms: [{ at: 23.7, scale: 1.22 }, { at: 24.75, scale: 1.34 }, { at: 26.0, scale: 1.24 }],
    caps: [
      { from: 23.75, big: "C'est vraiment un *beau* *cadeau,*" },
      { from: 24.75, big: "tu peux y mettre du *cœur*" },
      { from: 25.55, big: "et qu'il pourra *garder* dedans." },
    ],
  },
  {
    kind: "md",
    from: 26.65,
    node: (
      <CdDesk
        lead={{ at: 26.7, text: "pour une partie un peu plus" }}
        key1={{ at: 27.7, text: "technique," }}
        pieces={[
          { at: 28.55, img: "keyboard", x: 120, y: 640, w: 840, from: [-1100, 0], rot: -3, label: { at: 30.0, text: "MX Master" }, anchor: [780, 720], labelPos: [930, 560] },
          { at: 30.8, img: "organizer", x: 170, y: 1060, w: 740, from: [1100, 0], rot: 3, label: { at: 31.4, text: "Bellroy" }, anchor: [330, 1260], labelPos: [150, 1560] },
        ]}
        note={{ at: 31.95, text: "le must", pos: [640, 1520] }}
      />
    ),
  },
  {
    kind: "md",
    from: 32.42,
    node: <CdFrame img="tote" lightAt={32.5} title={{ at: 32.7, text: "le sac en cuir" }} key1={{ at: 33.3, text: "fourre-tout" }} brand={{ at: 34.15, text: "The Attico" }} />,
  },
  {
    kind: "fc",
    from: 34.55,
    zooms: [{ at: 34.55, scale: 1.22 }, { at: 35.0, scale: 1.3, push: 30 }],
    caps: [
      { from: 34.6, big: "Commente *Noël*" },
      { from: 35.3, big: "et je t'envoie la *liste* avec les liens." },
    ],
    extra: <CommentCTA at={34.6} word={{ at: 35.0, text: "Noël" }} />,
  },
];

export const CANDICE01: ReelConfig = {
  src: "media/candice01_916.mp4",
  words: WORDS,
  keeps: KEEPS,
  scenes: SCENES,
  face: { x: 540, y: 620 },
  flow: true,
  capTheme: { bigFont: "CDisplay", bigWeight: 500, bigSpacing: "-0.01em", smallFont: "CDisplay", accent: "#F2622E", mode: "line", emFont: "CSerif" },
};
