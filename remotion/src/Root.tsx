import React from 'react';
import {Composition} from 'remotion';
import {StepList, stepListDefaults} from './StepList';

// Deglau-Einblendungen mit Remotion (06.12.2026). Rendern: siehe ../scripts/remotion_render.sh
export const Root: React.FC = () => (
  <>
    <Composition id="StepList" component={StepList} width={1080} height={1000} fps={30}
      durationInFrames={231} defaultProps={stepListDefaults}
      calculateMetadata={({props}) => ({durationInFrames: Math.round((props as any).dur * 30)})} />
  </>
);
