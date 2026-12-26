import React, { useMemo } from "react";
import {
  AbsoluteFill,
  Audio,
  Img,
  Sequence,
  interpolate,
  spring,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
  random,
} from "remotion";

export type Word = { text: string; start: number; dur: number };
export type EarthProps = {
  title: string;
  audio: string;
  images: string[];
  words: Word[];
  audioSeconds: number;
};

export const INTRO = 2.2; // dramatic title-only hold before narration
export const TAIL = 0.6;

const file = (p: string) => (p ? staticFile(p) : "");

/* ---------------------------------------------------------------- Starfield */
const Starfield: React.FC = () => {
  const frame = useCurrentFrame();
  const { width, height } = useVideoConfig();
  const stars = useMemo(
    () =>
      new Array(90).fill(0).map((_, i) => ({
        x: random(`x${i}`) * width,
        y: random(`y${i}`) * height,
        r: 0.6 + random(`r${i}`) * 2.2,
        tw: random(`t${i}`),
      })),
    [width, height]
  );
  return (
    <AbsoluteFill>
      {stars.map((s, i) => {
        const twinkle = 0.3 + 0.7 * Math.abs(Math.sin(frame / 18 + s.tw * 6.28));
        return (
          <div
            key={i}
            style={{
              position: "absolute",
              left: s.x,
              top: s.y,
              width: s.r,
              height: s.r,
              borderRadius: "50%",
              background: "#dbe7ff",
              opacity: twinkle,
            }}
          />
        );
      })}
    </AbsoluteFill>
  );
};

/* ------------------------------------------------------------- Image layer */
const Shots: React.FC<{ images: string[]; total: number }> = ({ images, total }) => {
  const { fps } = useVideoConfig();
  const n = Math.max(1, images.length);
  const per = total / n;
  const perFrames = Math.ceil(per * fps);
  const overlap = Math.round(0.6 * fps);
  return (
    <AbsoluteFill>
      {images.map((img, i) => (
        <Sequence
          key={i}
          from={Math.round(i * per * fps) - (i > 0 ? overlap : 0)}
          durationInFrames={perFrames + overlap * 2}
        >
          <Shot src={img} index={i} />
        </Sequence>
      ))}
    </AbsoluteFill>
  );
};

const Shot: React.FC<{ src: string; index: number }> = ({ src, index }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const fadeIn = interpolate(frame, [0, Math.round(0.6 * fps)], [0, 1], {
    extrapolateRight: "clamp",
  });
  const fadeOut = interpolate(
    frame,
    [durationInFrames - Math.round(0.6 * fps), durationInFrames],
    [1, 0],
    { extrapolateLeft: "clamp" }
  );
  const dir = index % 2 === 0 ? 1 : -1;
  const scale = interpolate(frame, [0, durationInFrames], [1.1, 1.22]);
  const panX = interpolate(frame, [0, durationInFrames], [dir * -22, dir * 22]);
  return (
    <AbsoluteFill style={{ opacity: Math.min(fadeIn, fadeOut) }}>
      <Img
        src={file(src)}
        style={{
          width: "100%",
          height: "100%",
          objectFit: "cover",
          transform: `scale(${scale}) translateX(${panX}px)`,
        }}
      />
      <AbsoluteFill
        style={{
          background:
            "radial-gradient(120% 80% at 50% 35%, rgba(0,0,0,0) 55%, rgba(0,0,0,0.55) 100%)," +
            "linear-gradient(to bottom, rgba(0,0,0,0.3) 0%, rgba(0,0,0,0) 22%, rgba(0,0,0,0) 52%, rgba(5,8,20,0.88) 100%)",
        }}
      />
    </AbsoluteFill>
  );
};

/* ---------------------------------------------------------------- Captions */
function groupLines(words: Word[]) {
  const lines: Word[][] = [];
  let cur: Word[] = [];
  let chars = 0;
  for (const w of words) {
    const t = w.text.trim();
    if (!t) continue;
    if (cur.length && (cur.length >= 4 || chars + t.length > 20)) {
      lines.push(cur);
      cur = [];
      chars = 0;
    }
    cur.push(w);
    chars += t.length + 1;
  }
  if (cur.length) lines.push(cur);
  return lines.map((ws, i, arr) => ({
    words: ws,
    start: ws[0].start,
    end:
      i + 1 < arr.length
        ? arr[i + 1][0].start
        : ws[ws.length - 1].start + ws[ws.length - 1].dur + 0.4,
  }));
}

const Captions: React.FC<{ words: Word[] }> = ({ words }) => {
  const frame = useCurrentFrame();
  const { fps, height } = useVideoConfig();
  const t = frame / fps;
  const lines = useMemo(() => groupLines(words), [words]);
  const line = lines.find((l) => t >= l.start && t < l.end);
  if (!line) return null;
  return (
    <AbsoluteFill
      style={{ alignItems: "center", justifyContent: "flex-end", paddingBottom: height * 0.27 }}
    >
      <div
        style={{
          display: "flex",
          flexWrap: "wrap",
          justifyContent: "center",
          gap: "6px 26px",
          maxWidth: "86%",
          fontFamily: "'Arial Black', Arial, sans-serif",
          fontWeight: 900,
          fontSize: 84,
          lineHeight: 1.1,
          textAlign: "center",
        }}
      >
        {line.words.map((w, i) => {
          const spoken = t >= w.start - 0.03;
          const active = spoken && t < w.start + Math.max(w.dur, 0.2);
          const scale = active ? 1.06 : 1;
          return (
            <span
              key={i}
              style={{
                display: "inline-block",
                color: active ? "#ffd24a" : spoken ? "#ffffff" : "rgba(255,255,255,0.4)",
                textShadow: "0 5px 20px rgba(0,0,0,0.95), 0 0 3px #000",
                WebkitTextStroke: "2px rgba(0,0,0,0.7)",
                transform: `scale(${scale})`,
                transformOrigin: "center bottom",
              }}
            >
              {w.text.trim()}
            </span>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};

/* -------------------------------------------------------------- Title card */
const TitleCard: React.FC<{ title: string }> = ({ title }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const appear = spring({ frame, fps, config: { damping: 16 }, durationInFrames: 26 });
  const out = interpolate(frame, [fps * (INTRO - 0.5), fps * INTRO], [1, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const y = interpolate(appear, [0, 1], [50, 0]);
  const letter = interpolate(appear, [0, 1], [22, 3]);
  const kicker = interpolate(frame, [6, 24], [0, 1], { extrapolateRight: "clamp" });
  return (
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", opacity: out }}>
      <div style={{ textAlign: "center", transform: `translateY(${y}px)` }}>
        <div
          style={{
            color: "#7fb0ff",
            fontFamily: "Arial, sans-serif",
            fontSize: 34,
            letterSpacing: 10,
            textTransform: "uppercase",
            marginBottom: 26,
            opacity: kicker * 0.95,
          }}
        >
          History of Earth
        </div>
        <div
          style={{
            color: "#fff",
            fontFamily: "'Arial Black', Arial, sans-serif",
            fontWeight: 900,
            fontSize: 104,
            letterSpacing: letter,
            lineHeight: 1.05,
            maxWidth: 940,
            textShadow: "0 8px 44px rgba(0,0,0,0.85)",
          }}
        >
          {title}
        </div>
      </div>
    </AbsoluteFill>
  );
};

const Progress: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const p = frame / durationInFrames;
  return (
    <AbsoluteFill style={{ justifyContent: "flex-start" }}>
      <div style={{ height: 8, width: `${p * 100}%`, background: "linear-gradient(90deg,#4f8cff,#9ad0ff)" }} />
    </AbsoluteFill>
  );
};

const BottomTag: React.FC<{ title: string }> = ({ title }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const op = interpolate(frame, [fps * 0.2, fps * 0.7], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  return (
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "flex-end", paddingBottom: 96, opacity: op }}>
      <div
        style={{
          color: "#fff",
          fontFamily: "'Arial Black', Arial, sans-serif",
          fontWeight: 900,
          fontSize: 42,
          opacity: 0.92,
          textShadow: "0 4px 18px rgba(0,0,0,0.9)",
        }}
      >
        {title}
      </div>
    </AbsoluteFill>
  );
};

/* --------------------------------------------------------------- Composite */
export const EarthVideo: React.FC<EarthProps> = ({ title, audio, images, words, audioSeconds }) => {
  const { fps } = useVideoConfig();
  const introFrames = Math.round(INTRO * fps);
  return (
    <AbsoluteFill style={{ background: "radial-gradient(130% 100% at 50% 20%, #10203f 0%, #060a18 55%, #02030a 100%)" }}>
      <Starfield />
      {/* Narration segment starts after the dramatic intro; frame resets to 0
          here so word timings (relative to audio) line up exactly. */}
      <Sequence from={introFrames}>
        <Shots images={images} total={audioSeconds} />
        <Captions words={words} />
        <BottomTag title={title} />
        {audio ? <Audio src={file(audio)} /> : null}
      </Sequence>
      <Sequence durationInFrames={introFrames}>
        <TitleCard title={title} />
      </Sequence>
      <Progress />
    </AbsoluteFill>
  );
};
