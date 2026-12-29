import { loadFont } from "@remotion/fonts";
import { staticFile } from "remotion";
import { HELV, POP, SF } from "./tokens";

const faces: [string, string, string, string][] = [
  [HELV, "fonts/NimbusSans-Regular.otf", "400", "normal"],
  [HELV, "fonts/NimbusSans-Italic.otf", "400", "italic"],
  [HELV, "fonts/NimbusSans-Bold.otf", "700", "normal"],
  [HELV, "fonts/NimbusSans-BoldItalic.otf", "700", "italic"],
  [SF, "fonts/Inter-Regular.otf", "400", "normal"],
  [SF, "fonts/Inter-Italic.otf", "400", "italic"],
  [SF, "fonts/Inter-Medium.otf", "500", "normal"],
  [SF, "fonts/Inter-MediumItalic.otf", "500", "italic"],
  [SF, "fonts/Inter-SemiBold.otf", "600", "normal"],
  [POP, "fonts/Poppins-600.ttf", "600", "normal"],
  [POP, "fonts/Poppins-600i.ttf", "600", "italic"],
  // per-reel themes (Bistrot Ravito)
  ["Fraunces", "fonts/Fraunces-900.ttf", "900", "normal"],
  ["Caveat", "fonts/Caveat-700.ttf", "700", "normal"],
  ["ArchivoBlack", "fonts/ArchivoBlack.ttf", "400", "normal"],
  // Candice (fashion): tight grotesk + editorial serif
  ["CDisplay", "fonts/InterDisplay-Medium.otf", "500", "normal"],
  ["CDisplay", "fonts/InterDisplay-Light.otf", "300", "normal"],
  ["CSerif", "fonts/LiberationSerif-Regular.ttf", "400", "normal"],
  ["CSerif", "fonts/LiberationSerif-Italic.ttf", "400", "italic"],
  ["InstrumentSerif", "fonts/InstrumentSerif-Regular.ttf", "400", "normal"],
  ["InstrumentSerif", "fonts/InstrumentSerif-Italic.ttf", "400", "italic"],
  ["InterTight", "fonts/InterTight.ttf", "100 900", "normal"],
  ["DMSans", "fonts/DMSans.ttf", "100 1000", "normal"],
  ["Manrope", "fonts/Manrope.ttf", "200 800", "normal"],
  ["Cormorant", "fonts/CormorantGaramond.ttf", "300 700", "normal"],
  ["Cormorant", "fonts/CormorantGaramond-Italic.ttf", "300 700", "italic"],
  ["PlayfairIt", "fonts/PlayfairDisplay-Italic.ttf", "400 900", "italic"],
];

export const fontsReady = Promise.all(
  faces.map(([family, file, weight, style]) => loadFont({ family, url: staticFile(file), weight, style })),
);
