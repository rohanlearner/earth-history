import React from "react";
import { Composition } from "remotion";
import { EarthVideo, INTRO, TAIL } from "./EarthVideo";

const W = 1080;
const H = 1920;
const FPS = 30;

export const RemotionRoot: React.FC = () => {
  return (
    <Composition
      id="EarthVideo"
      component={EarthVideo}
      width={W}
      height={H}
      fps={FPS}
      durationInFrames={FPS * 40}
      defaultProps={{
        title: "The Birth of Earth",
        audio: "",
        images: [] as string[],
        words: [] as { text: string; start: number; dur: number }[],
        audioSeconds: 36,
      }}
      calculateMetadata={({ props }) => ({
        durationInFrames: Math.ceil((INTRO + (props.audioSeconds || 36) + TAIL) * FPS),
        fps: FPS,
        width: W,
        height: H,
      })}
    />
  );
};
