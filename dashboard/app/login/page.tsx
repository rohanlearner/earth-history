"use client";
import { useState } from "react";

export default function Login() {
  const [password, setPassword] = useState("");
  const [err, setErr] = useState("");
  const [busy, setBusy] = useState(false);

  async function submit(e: React.FormEvent) {
    e.preventDefault();
    setBusy(true);
    setErr("");
    const r = await fetch("/api/login", {
      method: "POST",
      headers: { "content-type": "application/json" },
      body: JSON.stringify({ password }),
    });
    if (r.ok) {
      window.location.href = "/";
    } else {
      const j = await r.json().catch(() => ({}));
      setErr(j.error || "Login failed");
      setBusy(false);
    }
  }

  return (
    <div className="wrap">
      <form className="login" onSubmit={submit}>
        <h1>Earth History</h1>
        <p className="sub">Control panel — admin sign in</p>
        <input
          className="input"
          type="password"
          placeholder="Admin password"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
          autoFocus
        />
        <div className="err">{err}</div>
        <button className="btn" disabled={busy || !password}>
          {busy ? "Signing in…" : "Sign in"}
        </button>
      </form>
    </div>
  );
}
