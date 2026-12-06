import React from 'react';
import {AbsoluteFill, Easing, interpolate, useCurrentFrame, useVideoConfig} from 'remotion';
import {FONT, GRN, fadeOut, pop} from './common';
// Geld-Zähler: Box poppt, Zahl zählt hoch, am Ende kleiner Puls
export const Counter: React.FC<{prefix: string; from: number; to: number; dur: number}> = ({prefix, from, to}) => {
  const f = useCurrentFrame(); const {fps, durationInFrames} = useVideoConfig();
  const p = pop(f, fps); const end = Math.round(durationInFrames * 0.6);
  const v = interpolate(f, [6, end], [from, to], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)});
  const puls = pop(f, fps, end, 6, 300); const txt = prefix + Math.round(v).toLocaleString('en-US');
  return (
    <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', opacity: fadeOut(f, durationInFrames)}}>
      <div style={{transform: `scale(${interpolate(p, [0, 1], [0.5, 1]) * (f > end ? 1 + 0.08 * (1 - puls) : 1)})`, opacity: Math.min(1, p * 2),
        display: 'flex', alignItems: 'center', gap: 22, padding: '14px 36px 14px 18px', borderRadius: 34, border: `7px solid ${GRN}`,
        background: 'rgba(8,36,16,0.92)', boxShadow: `0 0 30px ${GRN}88`, fontFamily: FONT}}>
        <div style={{width: 96, height: 96, borderRadius: 48, background: GRN, color: '#111', fontSize: 66, display: 'flex',
          alignItems: 'center', justifyContent: 'center'}}>$</div>
        <div style={{color: GRN, fontSize: Math.min(104, 900 / Math.max(5, txt.length)), textShadow: `0 0 14px ${GRN}`}}>{txt}</div>
      </div>
    </AbsoluteFill>);
};
