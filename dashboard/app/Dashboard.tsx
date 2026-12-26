"use client";
import { useEffect, useMemo, useState } from "react";
import type { Topic } from "@/lib/topics";

type Job = {
  id: string;
  topic_id: string;
  topic_title: string;
  status: "queued" | "rendering" | "done" | "error";
  video_url: string | null;
  error: string | null;
  created_at: string;
  finished_at: string | null;
};

const VOICES = [
  ["en-US-AndrewMultilingualNeural", "Andrew (warm storyteller)"],
  ["en-US-BrianMultilingualNeural", "Brian (deep)"],
  ["en-US-AvaMultilingualNeural", "Ava (female)"],
  ["en-AU-WilliamMultilingualNeural", "William (AU)"],
  ["en-US-GuyNeural", "Guy (classic)"],
];

export default function Dashboard({ topics }: { topics: Topic[] }) {
  const [jobs, setJobs] = useState<Job[]>([]);
  const [voice, setVoice] = useState(VOICES[0][0]);
  const [engine, setEngine] = useState("remotion");
  const [busy, setBusy] = useState<string | null>(null);

  async function load() {
    const r = await fetch("/api/jobs", { cache: "no-store" });
    if (r.ok) setJobs((await r.json()).jobs || []);
  }
  useEffect(() => {
    load();
    const t = setInterval(load, 5000);
    return () => clearInterval(t);
  }, []);

  // latest job per topic -> status shown on the card
  const statusByTopic = useMemo(() => {
    const m: Record<string, Job> = {};
    for (const j of jobs) if (!m[j.topic_id]) m[j.topic_id] = j; // jobs are newest-first
    return m;
  }, [jobs]);

  async function generate(topic: Topic) {
    setBusy(topic.id);
    const r = await fetch("/api/jobs", {
      method: "POST",
      headers: { "content-type": "application/json" },
      body: JSON.stringify({ topic_id: topic.id, voice, engine }),
    });
    if (!r.ok) {
      const j = await r.json().catch(() => ({}));
      alert(j.error === "already queued" ? "Already in the queue." : `Error: ${j.error}`);
    }
    await load();
    setBusy(null);
  }

  async function logout() {
    await fetch("/api/logout", { method: "POST" });
    window.location.href = "/login";
  }

  const active = jobs.filter((j) => j.status === "queued" || j.status === "rendering");
  const done = jobs.filter((j) => j.status === "done" || j.status === "error").slice(0, 12);

  return (
    <div className="wrap">
      <div className="header">
        <div>
          <h1>🌍 Earth History — Control Panel</h1>
          <p className="sub">
            Click an episode to queue it. Your PC renders it and the video appears below.
          </p>
        </div>
        <button className="btn ghost" onClick={logout}>Sign out</button>
      </div>

      <div className="toolbar">
        <span className="sub" style={{ margin: 0 }}>Voice</span>
        <select className="select" value={voice} onChange={(e) => setVoice(e.target.value)}>
          {VOICES.map(([v, label]) => (
            <option key={v} value={v}>{label}</option>
          ))}
        </select>
        <span className="sub" style={{ margin: 0 }}>Style</span>
        <select className="select" value={engine} onChange={(e) => setEngine(e.target.value)}>
          <option value="remotion">Motion graphics (Remotion)</option>
          <option value="ffmpeg">Parallax (DepthFlow)</option>
        </select>
        <span className="sub" style={{ margin: 0 }}>
          {active.length ? `${active.length} in progress` : "idle"}
        </span>
      </div>

      <div className="grid">
        {topics.map((t, i) => {
          const j = statusByTopic[t.id];
          const st = j?.status;
          return (
            <div className="card" key={t.id}>
              <div className="no">Episode {String(i + 1).padStart(2, "0")}</div>
              <h3>{t.title}</h3>
              <div className="row">
                <span className={`badge ${st || "none"}`}>{st || "not made"}</span>
                <button
                  className="btn"
                  disabled={busy === t.id || st === "queued" || st === "rendering"}
                  onClick={() => generate(t)}
                >
                  {st === "rendering" ? "Rendering…" : st === "queued" ? "Queued" : "Generate"}
                </button>
              </div>
              {j?.status === "done" && j.video_url && (
                <video src={j.video_url} controls preload="none" />
              )}
            </div>
          );
        })}
      </div>

      <h2 className="section-title">Recent renders</h2>
      <div className="jobs">
        {done.length === 0 && <div className="sub">Nothing rendered yet.</div>}
        {done.map((j) => (
          <div className="job" key={j.id}>
            <div>
              <strong>{j.topic_title}</strong>{" "}
              <span className={`badge ${j.status}`}>{j.status}</span>
              {j.error && <div><small>{j.error}</small></div>}
            </div>
            {j.video_url && (
              <a className="btn ghost" href={j.video_url} target="_blank" rel="noreferrer">
                Download
              </a>
            )}
          </div>
        ))}
      </div>
    </div>
  );
}
