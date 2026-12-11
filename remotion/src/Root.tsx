import React from 'react';
import {Composition} from 'remotion';
import {StepList, stepListDefaults} from './StepList';
import {Stamp} from './Stamp';
import {Place} from './Place';
import {Counter} from './Counter';
import {Cta} from './Cta';
import {InfoPanel} from './InfoPanel';
import {SteamSale, steamSaleDefaults} from './SteamSale';

// Deglau-Einblendungen mit Remotion (06.12.2026). Rendern: python3 ../scripts/rov.py ...
const dur = ({props}: any) => ({durationInFrames: Math.max(1, Math.round(props.dur * 30))});
export const Root: React.FC = () => (
  <>
    <Composition id="StepList" component={StepList} width={1080} height={1000} fps={30} durationInFrames={231} defaultProps={stepListDefaults}
      calculateMetadata={({props}: any) => ({durationInFrames: Math.round(props.dur * 30)})} />
    <Composition id="Stamp" component={Stamp} width={1000} height={380} fps={30} durationInFrames={42}
      defaultProps={{text: 'KEINE POLIZEI', color: '#39FF14', dur: 1.4}} calculateMetadata={dur} />
    <Composition id="Place" component={Place} width={900} height={170} fps={30} durationInFrames={48}
      defaultProps={{text: 'NEPTUNE CIRCLE', dur: 1.6}} calculateMetadata={dur} />
    <Composition id="Counter" component={Counter} width={760} height={220} fps={30} durationInFrames={60}
      defaultProps={{prefix: '$', from: 0, to: 40650, dur: 2.0}} calculateMetadata={dur} />
    <Composition id="Cta" component={Cta} width={900} height={300} fps={30} durationInFrames={90}
      defaultProps={{line1: 'FOLG MIR FÜR MEHR GTA 6', dur: 3.0}} calculateMetadata={dur} />
    <Composition id="InfoPanel" component={InfoPanel} width={900} height={400} fps={30} durationInFrames={180}
      defaultProps={{tag: 'SO GEHT\'S', title: '2 MÖGLICHKEITEN', dur: 6, items: [['Scheibe einschlagen = Alarm', 0.8], ['Schlüsselkloner = keine Polizei', 2.5]] as [string, number][]}}
      calculateMetadata={({props}: any) => ({durationInFrames: Math.round(props.dur * 30), height: 130 + 86 * props.items.length})} />
    <Composition id="SteamSale" component={SteamSale} width={1080} height={1920} fps={30} durationInFrames={135}
      defaultProps={steamSaleDefaults} calculateMetadata={dur} />
  </>
);
