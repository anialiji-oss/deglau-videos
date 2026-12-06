import {interpolate, spring, staticFile} from 'remotion';
const font = new FontFace('Deglau', `url(${staticFile('caption.ttf')})`);
font.load().then((f) => document.fonts.add(f));
export const YEL = '#FFD000', PINK = '#FF3B8C', GRN = '#39FF14';
export const FONT = 'Deglau';
// Einblenden mit Federn + Ausblenden in den letzten 6 Frames
export const pop = (f: number, fps: number, delay = 0, damping = 12, stiffness = 180) =>
  spring({frame: f - delay, fps, config: {damping, stiffness}});
export const fadeOut = (f: number, total: number) =>
  interpolate(f, [total - 6, total], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
