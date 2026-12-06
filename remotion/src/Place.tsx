import React from 'react';
import {AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig} from 'remotion';
import {FONT, YEL, fadeOut, pop} from './common';
// Gelbes Ortsschild mit Pin, rutscht von unten rein
export const Place: React.FC<{text: string; dur: number}> = ({text}) => {
  const f = useCurrentFrame(); const {fps, durationInFrames} = useVideoConfig();
  const p = pop(f, fps, 0, 11, 190); const fs = Math.min(54, 1300 / Math.max(8, text.length));
  return (
    <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', opacity: fadeOut(f, durationInFrames)}}>
      <div style={{transform: `translateY(${(1 - p) * 60}px) scale(${interpolate(p, [0, 1], [0.5, 1])}) rotate(-3deg)`, opacity: Math.min(1, p * 2),
        background: YEL, border: '6px solid #111', borderRadius: 18, padding: '10px 30px', display: 'flex', alignItems: 'center', gap: 14,
        boxShadow: '0 8px 0 #111, 0 14px 30px rgba(0,0,0,0.5)', fontFamily: FONT, fontSize: fs, color: '#111'}}>
        <svg width={fs * 0.8} height={fs} viewBox="0 0 24 30"><path d="M12 0C5.4 0 0 5.2 0 11.7 0 20.5 12 30 12 30s12-9.5 12-18.3C24 5.2 18.6 0 12 0zm0 16a4.5 4.5 0 110-9 4.5 4.5 0 010 9z" fill="#E8203A"/></svg>
        {text}
      </div>
    </AbsoluteFill>);
};
