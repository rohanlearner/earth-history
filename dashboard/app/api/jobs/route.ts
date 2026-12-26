import { NextResponse } from "next/server";
import { supabaseAdmin } from "@/lib/supabaseAdmin";
import { TOPICS } from "@/lib/topics";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

// GET /api/jobs -> recent jobs
export async function GET() {
  const { data, error } = await supabaseAdmin()
    .from("jobs")
    .select("*")
    .order("created_at", { ascending: false })
    .limit(100);
  if (error) return NextResponse.json({ error: error.message }, { status: 500 });
  return NextResponse.json({ jobs: data });
}

// POST /api/jobs { topic_id } -> queue a render
export async function POST(req: Request) {
  const body = await req.json().catch(() => ({}));
  const topic = TOPICS.find((t) => t.id === body.topic_id);
  if (!topic) return NextResponse.json({ error: "unknown topic" }, { status: 400 });

  // Don't double-queue the same topic if one is already pending.
  const { data: existing } = await supabaseAdmin()
    .from("jobs")
    .select("id")
    .eq("topic_id", topic.id)
    .in("status", ["queued", "rendering"])
    .limit(1);
  if (existing && existing.length) {
    return NextResponse.json({ error: "already queued" }, { status: 409 });
  }

  const { data: settings } = await supabaseAdmin()
    .from("settings").select("voice, engine").eq("id", 1).single();

  const { data, error } = await supabaseAdmin()
    .from("jobs")
    .insert({
      topic_id: topic.id,
      topic_title: topic.title,
      status: "queued",
      voice: body.voice || settings?.voice || null,
      engine: body.engine || settings?.engine || null,
    })
    .select()
    .single();
  if (error) return NextResponse.json({ error: error.message }, { status: 500 });
  return NextResponse.json({ job: data });
}
