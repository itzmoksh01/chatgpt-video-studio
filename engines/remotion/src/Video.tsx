import React from "react";
import {AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig} from "remotion";

export const StudioVideo: React.FC = () => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const opacity = interpolate(frame, [0, 18, 150, 179], [0, 1, 1, 0], {extrapolateRight: "clamp"});
  const rise = interpolate(frame, [0, 30], [50, 0], {extrapolateRight: "clamp"});
  const pulse = 1 + Math.sin((frame / fps) * Math.PI * 2) * 0.012;
  return (
    <AbsoluteFill style={{background: "linear-gradient(145deg,#0b1020,#202a3d 55%,#090d16)", color: "#f4f0e8", justifyContent: "center", alignItems: "center", fontFamily: "Arial, sans-serif"}}>
      <div style={{position:"absolute", inset:70, border:"2px solid #d8bd83", borderRadius:28, opacity:0.8}} />
      <div style={{opacity, transform:`translateY(${rise}px) scale(${pulse})`, textAlign:"center", padding:90}}>
        <div style={{fontSize:30, letterSpacing:12, color:"#d8bd83", marginBottom:42}}>MOTION / STORY / DESIGN</div>
        <div style={{fontSize:100, lineHeight:1.04, fontWeight:800, letterSpacing:-4}}>MAKE<br/>IT MOVE.</div>
        <div style={{fontSize:32, marginTop:48, color:"#c5cad4"}}>A visual story, built frame by frame.</div>
      </div>
      <div style={{position:"absolute", bottom:130, fontSize:22, letterSpacing:5, color:"#d8bd83"}}>CHATGPT VIDEO STUDIO</div>
    </AbsoluteFill>
  );
};
