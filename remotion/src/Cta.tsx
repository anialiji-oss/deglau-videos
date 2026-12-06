import React from 'react';
import {AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig} from 'remotion';
import {FONT, PINK, YEL, fadeOut, pop} from './common';
// Folgen-Button + Video speichern, Finger-Tipp mit Welle
export const Cta: React.FC<{line1: string; dur: number}> = ({line1}) => {
  const f = useCurrentFrame(); const {fps, durationInFrames} = useVideoConfig();
  const rows: [string, string, number][] = [[line1, PINK, 0], ['VIDEO SPEICHERN', YEL, 14]];
  return (
    <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', gap: 26, opacity: fadeOut(f, durationInFrames)}}>
      {rows.map(([t, c, d], i) => {
        const p = pop(f, fps, d); const tap = f - d - 12; const press = tap > 0 && tap < 8 ? 0.94 : 1;
        const ring = interpolate(tap, [0, 16], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
        return (
          <div key={i} style={{position: 'relative', transform: `scale(${interpolate(p, [0, 1], [0.5, 1]) * press})`, opacity: Math.min(1, p * 2),
            width: 760, height: 104, borderRadius: 52, border: `6px solid ${c}`, background: 'rgba(20,14,30,0.92)',
            boxShadow: `0 0 24px ${c}99`, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: FONT, fontSize: 48, color: 'white'}}>
            {t}
            {tap > 0 && ring < 1 ? <div style={{position: 'absolute', right: 70, top: 52 - 20 - ring * 30, width: 40 + ring * 60, height: 40 + ring * 60,
              marginRight: -ring * 30, borderRadius: '50%', border: '5px solid white', opacity: 1 - ring}} /> : null}
          </div>);
      })}
    </AbsoluteFill>);
};
