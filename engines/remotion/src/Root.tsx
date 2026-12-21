import React from "react";
import {Composition} from "remotion";
import {StudioVideo, StudioVideoProps} from "./Video";

export const Root: React.FC = () => (
  <Composition
    id="StudioVideo"
    component={StudioVideo}
    defaultProps={{
      headline: "MAKE IT MOVE",
      subtitle: "A visual story, built frame by frame.",
      accent: "#d8bd83",
      background: "#10131f",
      brand: "CHATGPT VIDEO STUDIO",
    }}
    durationInFrames={180}
    fps={30}
    width={1080}
    height={1920}
  />
);
