import { createClient, SupabaseClient } from "@supabase/supabase-js";

// Lazy singleton. Created on first use (request time) so a missing env var
// during `next build` page-data collection doesn't crash the build.
let _client: SupabaseClient | null = null;

export function supabaseAdmin(): SupabaseClient {
  if (!_client) {
    const url = process.env.SUPABASE_URL;
    const key = process.env.SUPABASE_SERVICE_ROLE_KEY;
    if (!url || !key) {
      throw new Error("SUPABASE_URL and SUPABASE_SERVICE_ROLE_KEY must be set");
    }
    _client = createClient(url, key, { auth: { persistSession: false } });
  }
  return _client;
}
