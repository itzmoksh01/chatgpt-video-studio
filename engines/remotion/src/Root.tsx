import React from "react";
import {Composition} from "remotion";
import {StudioVideo} from "./Video";

export const Root: React.FC = () => (
  <Composition
    id="StudioVideo"
    component={StudioVideo}
    durationInFrames={180}
    fps={30}
    width={1080}
    height={1920}
  />
);
