import React from 'react';
import {AbsoluteFill, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';

const font = new FontFace('Deglau', `url(${staticFile('caption.ttf')})`);
font.load().then((f) => document.fonts.add(f));

export const stepListDefaults = {
  title: 'ALLE SCHRITTE', sub: 'Screenshot machen!', dur: 7.7, step: 0.22,
  rows: [['1', 'Rialto Islands – Vespucci Island'], ['2', 'Neptune Circle: gelbe Villa'], ['3', 'Clone Key', 'Randy']] as string[][],
};
const YEL = '#FFD000', PINK = '#FF3B8C', GRN = '#39FF14';

export const StepList: React.FC<typeof stepListDefaults> = ({title, sub, dur, step, rows}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const pop = spring({frame: f, fps, config: {damping: 14, stiffness: 160}});
  const out = interpolate(f, [dur * fps - 8, dur * fps], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const shine = interpolate(f % 60, [0, 60], [-120, 220]);
  return (
    <AbsoluteFill style={{alignItems: 'center', justifyContent: 'flex-start', paddingTop: 30, fontFamily: 'Deglau', opacity: out}}>
      <div style={{width: 960, transform: `scale(${0.6 + 0.4 * pop}) rotate(${(1 - pop) * -4}deg)`, opacity: pop,
        background: 'linear-gradient(160deg, rgba(20,20,28,0.94), rgba(8,8,12,0.94))', borderRadius: 38,
        border: `6px solid ${YEL}`, boxShadow: `0 0 40px rgba(255,208,0,0.45), 0 18px 50px rgba(0,0,0,0.6)`,
        padding: '30px 34px 34px', position: 'relative', overflow: 'hidden'}}>
        <div style={{position: 'absolute', top: 0, bottom: 0, width: 90, left: `${shine}%`, transform: 'skewX(-20deg)',
          background: 'linear-gradient(90deg, transparent, rgba(255,255,255,0.10), transparent)'}} />
        <div style={{textAlign: 'center', color: 'white', fontSize: 70, letterSpacing: 1, textShadow: '0 4px 0 #000'}}>{title}</div>
        <div style={{textAlign: 'center', color: YEL, fontSize: 32, marginTop: -4, marginBottom: 18}}>{sub}</div>
        {rows.map(([n, text, badge], i) => {
          const s = spring({frame: f - 10 - i * step * fps, fps, config: {damping: 13, stiffness: 170}});
          const tick = spring({frame: f - 22 - i * step * fps, fps, config: {damping: 9, stiffness: 220}});
          return (
            <div key={i} style={{display: 'flex', alignItems: 'center', gap: 18, margin: '10px 0', padding: '12px 16px',
              borderRadius: 20, background: i % 2 ? 'rgba(255,255,255,0.06)' : 'rgba(255,255,255,0.11)',
              transform: `translateX(${(1 - s) * 140}px)`, opacity: s}}>
              <div style={{width: 58, height: 58, borderRadius: 29, background: PINK, color: 'white', fontSize: 34,
                display: 'flex', alignItems: 'center', justifyContent: 'center', flexShrink: 0, boxShadow: '0 3px 0 #000'}}>{n}</div>
              <div style={{color: 'white', fontSize: 37, flex: 1, lineHeight: 1.1}}>{text}</div>
              {badge ? <div style={{background: YEL, color: '#111', fontSize: 28, padding: '6px 14px', borderRadius: 12}}>{badge}</div> : null}
              <div style={{width: 44, height: 44, borderRadius: 22, background: GRN, color: '#111', fontSize: 30,
                display: 'flex', alignItems: 'center', justifyContent: 'center', transform: `scale(${tick})`, flexShrink: 0}}>✓</div>
            </div>);
        })}
      </div>
    </AbsoluteFill>);
};
