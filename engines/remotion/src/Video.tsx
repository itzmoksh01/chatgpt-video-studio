import React from "react";
import {AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig} from "remotion";

export type StudioVideoProps = {
  headline?: string;
  subtitle?: string;
  accent?: string;
  background?: string;
  brand?: string;
};

export const StudioVideo: React.FC<StudioVideoProps> = ({
  headline = "MAKE IT MOVE",
  subtitle = "A visual story, built frame by frame.",
  accent = "#d8bd83",
  background = "#10131f",
  brand = "CHATGPT VIDEO STUDIO",
}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const opacity = interpolate(frame, [0, 18, 150, 179], [0, 1, 1, 0], {extrapolateRight: "clamp"});
  const rise = interpolate(frame, [0, 30], [50, 0], {extrapolateRight: "clamp"});
  const pulse = 1 + Math.sin((frame / fps) * Math.PI * 2) * 0.012;

  return (
    <AbsoluteFill style={{background: `linear-gradient(145deg,${background},#202a3d 55%,#090d16)`, color: "#f4f0e8", justifyContent: "center", alignItems: "center", fontFamily: "Arial, sans-serif"}}>
      <div style={{position:"absolute", inset:70, border:`2px solid ${accent}`, borderRadius:28, opacity:0.8}} />
      <div style={{opacity, transform:`translateY(${rise}px) scale(${pulse})`, textAlign:"center", padding:90}}>
        <div style={{fontSize:30, letterSpacing:12, color:accent, marginBottom:42}}>MOTION / STORY / DESIGN</div>
        <div style={{fontSize:100, lineHeight:1.04, fontWeight:800, letterSpacing:-4, whiteSpace:"pre-line"}}>{headline}</div>
        <div style={{fontSize:32, marginTop:48, color:"#c5cad4"}}>{subtitle}</div>
      </div>
      <div style={{position:"absolute", bottom:130, fontSize:22, letterSpacing:5, color:accent}}>{brand}</div>
    </AbsoluteFill>
  );
};
