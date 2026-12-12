import React from 'react';
import {AbsoluteFill, Img, interpolate, random, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {FONT, fadeOut, pop} from './common';
// Steam-Sale-Intro (Deglau 11.12.2026, nach Referenz-TikTok): Steam-Logo knallt in die Mitte,
// drumherum Rabatt-Schilder, weiße Speed-Lines aus den Ecken/Rändern.
// start/stagger (Frames): wann das 1. Schild kommt + Abstand – für Plop-Sounds pro Schild (Free-Game-Intro, Deglau 12.12.).
type Badge = {text: string; x: number; y: number; rot: number; size: number; color: string};
export const steamSaleDefaults = {
  dur: 4.5,
  badges: [
    {text: '-90%', x: 540, y: 1380, rot: -4, size: 1.5, color: '#FF2E2E'},
    {text: '-80%', x: 215, y: 560, rot: -14, size: 1.0, color: '#FFD000'},
    {text: '-100%', x: 865, y: 600, rot: 12, size: 1.05, color: '#39FF14'},
    {text: '-75%', x: 180, y: 1050, rot: 9, size: 0.9, color: '#FF3B8C'},
    {text: '-90%', x: 890, y: 1080, rot: -10, size: 0.95, color: '#FFD000'},
    {text: '-50%', x: 300, y: 330, rot: 8, size: 0.75, color: '#3FC5FF'},
    {text: '-95%', x: 780, y: 360, rot: -7, size: 0.8, color: '#FF2E2E'},
  ] as Badge[],
};
const SpeedLines: React.FC<{f: number}> = ({f}) => {
  const seed = Math.floor(f / 2); const n = 46; const lines = [];
  for (let i = 0; i < n; i++) {
    const a = (i / n) * 360 + random(`a${seed}-${i}`) * 7;
    const len = 380 + random(`l${seed}-${i}`) * 420; const w = 6 + random(`w${seed}-${i}`) * 16;
    lines.push(<div key={i} style={{position: 'absolute', left: 540, top: 960, width: len, height: w,
      transformOrigin: '0 50%', transform: `rotate(${a}deg) translateX(${1150 - len}px)`,
      background: 'linear-gradient(90deg, rgba(255,255,255,0), rgba(255,255,255,0.95))',
      clipPath: 'polygon(0 50%, 100% 0, 100% 100%)'}} />);
  }
  return <AbsoluteFill style={{overflow: 'hidden'}}>{lines}</AbsoluteFill>;
};
export const SteamSale: React.FC<Partial<typeof steamSaleDefaults> & {start?: number; stagger?: number}> = ({badges = steamSaleDefaults.badges, start = 5, stagger = 3}: Partial<typeof steamSaleDefaults> & {start?: number; stagger?: number}) => {
  const f = useCurrentFrame(); const {fps, durationInFrames} = useVideoConfig();
  const p = pop(f, fps, 0, 15, 210);
  const s = interpolate(p, [0, 1], [2.0, 1]) * (1 + 0.025 * Math.sin(f / 4));
  const blur = interpolate(f, [0, 7], [10, 0], {extrapolateRight: 'clamp'});
  return (
    <AbsoluteFill style={{opacity: fadeOut(f, durationInFrames)}}>
      <SpeedLines f={f} />
      <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center'}}>
        <Img src={staticFile('steam_logo.png')} style={{width: 600, transform: `scale(${s})`, filter: `blur(${blur}px) drop-shadow(0 0 30px rgba(0,0,0,0.6))`}} />
      </AbsoluteFill>
      {badges.map((b, i) => {
        const q = pop(f, fps, start + i * stagger, 8, 240);
        const bob = Math.sin((f + i * 9) / 7) * 6;
        return (
          <div key={i} style={{position: 'absolute', left: b.x, top: b.y + bob, transform: `translate(-50%,-50%) rotate(${b.rot}deg) scale(${q * b.size})`,
            background: b.color, color: b.color === '#FFD000' || b.color === '#39FF14' ? '#111' : '#fff', fontFamily: FONT, fontSize: 88,
            padding: '6px 30px 10px', borderRadius: 22, border: '6px solid #fff', whiteSpace: 'nowrap',
            boxShadow: '0 10px 30px rgba(0,0,0,0.55)', textShadow: '0 3px 0 rgba(0,0,0,0.25)'}}>
            {b.text}
          </div>);
      })}
    </AbsoluteFill>);
};
