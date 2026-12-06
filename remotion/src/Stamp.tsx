import React from 'react';
import {AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig} from 'remotion';
import {FONT, fadeOut, pop} from './common';
// Stempel: knallt groß rein, federt auf Größe, leichter Glanz
export const Stamp: React.FC<{text: string; color: string; dur: number}> = ({text, color}) => {
  const f = useCurrentFrame(); const {fps, durationInFrames} = useVideoConfig();
  const p = pop(f, fps, 0, 10, 220);
  const s = interpolate(p, [0, 1], [2.3, 1]);
  const fs = Math.min(96, 1500 / Math.max(6, text.length));
  const shine = interpolate(f, [8, 24], [-30, 130], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', opacity: fadeOut(f, durationInFrames) * Math.min(1, p * 2)}}>
      <div style={{transform: `scale(${s}) rotate(-6deg)`, border: `9px solid ${color}`, borderRadius: 24, padding: '8px 34px',
        color, fontFamily: FONT, fontSize: fs, position: 'relative', overflow: 'hidden', background: 'rgba(10,10,14,0.55)',
        boxShadow: `0 0 26px ${color}, inset 0 0 18px ${color}55`, textShadow: `0 0 18px ${color}`}}>
        {text}
        <div style={{position: 'absolute', top: 0, bottom: 0, width: '22%', left: `${shine}%`, transform: 'skewX(-20deg)',
          background: 'linear-gradient(90deg, transparent, rgba(255,255,255,0.35), transparent)'}} />
      </div>
    </AbsoluteFill>);
};
