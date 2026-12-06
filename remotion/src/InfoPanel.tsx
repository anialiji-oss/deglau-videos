import React from 'react';
import {AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig} from 'remotion';
import {FONT, GRN, YEL, fadeOut, pop} from './common';
// Info-Box: Panel poppt, Punkte fliegen zur angegebenen Zeit mit grünem Haken rein
export const InfoPanel: React.FC<{tag?: string; title: string; dur: number; items: [string, number][]}> = ({tag, title, items}) => {
  const f = useCurrentFrame(); const {fps, durationInFrames} = useVideoConfig(); const p = pop(f, fps, 0, 13, 170);
  return (
    <AbsoluteFill style={{alignItems: 'center', justifyContent: 'flex-start', paddingTop: 10, opacity: fadeOut(f, durationInFrames), fontFamily: FONT}}>
      <div style={{width: 880, transform: `scale(${interpolate(p, [0, 1], [0.6, 1])})`, transformOrigin: 'top center', opacity: Math.min(1, p * 2),
        background: 'linear-gradient(160deg, rgba(22,22,30,0.94), rgba(8,8,12,0.94))', borderRadius: 30, border: `5px solid ${YEL}`,
        boxShadow: '0 0 30px rgba(255,208,0,0.35), 0 14px 40px rgba(0,0,0,0.6)', padding: '22px 24px 18px'}}>
        <div style={{display: 'flex', alignItems: 'center', gap: 18, marginBottom: 10}}>
          {tag ? <div style={{background: YEL, color: '#111', fontSize: 28, padding: '6px 16px', borderRadius: 14, whiteSpace: 'nowrap', flexShrink: 0}}>{tag}</div> : null}
          <div style={{color: 'white', fontSize: Math.min(50, 1250 / Math.max(8, title.length + (tag ? tag.length : 0))), whiteSpace: 'nowrap'}}>{title}</div>
        </div>
        {items.map(([t, at], i) => {
          const s = pop(f, fps, Math.round(at * fps), 13, 180); const tick = pop(f, fps, Math.round(at * fps) + 6, 8, 260);
          return (
            <div key={i} style={{display: 'flex', alignItems: 'center', gap: 18, margin: '8px 0', padding: '10px 14px', borderRadius: 18,
              background: 'rgba(255,255,255,0.09)', transform: `translateX(${(1 - s) * 120}px)`, opacity: s}}>
              <div style={{width: 50, height: 50, borderRadius: 25, background: GRN, color: '#111', fontSize: 34, display: 'flex',
                alignItems: 'center', justifyContent: 'center', transform: `scale(${tick})`, flexShrink: 0}}>✓</div>
              <div style={{color: 'white', whiteSpace: 'nowrap', fontSize: Math.min(42, 1250 / Math.max(10, t.length))}}>{t}</div>
            </div>);
        })}
      </div>
    </AbsoluteFill>);
};
