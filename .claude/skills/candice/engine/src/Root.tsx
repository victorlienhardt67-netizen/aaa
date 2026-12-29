import React from "react";
import { Composition, staticFile } from "remotion";
import { loadFont } from "@remotion/fonts";
import { makeReel, framesOf } from "./Reel";
import { SERIF } from "./kit";
import { PLAN } from "./edit/plan";

for (const [f, style] of [["Regular", "normal"], ["Italic", "italic"]] as const) loadFont({ family: SERIF, url: staticFile(`fonts/InstrumentSerif-${f}.ttf`), weight: "400", style });
const Reel = makeReel(PLAN);
export const Root: React.FC = () => <Composition id="Reel" component={Reel} durationInFrames={framesOf(PLAN)} fps={30} width={1080} height={1920} />;
