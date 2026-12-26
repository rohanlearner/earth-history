import { TOPICS } from "@/lib/topics";
import Dashboard from "./Dashboard";

export const dynamic = "force-dynamic";

export default function Page() {
  return <Dashboard topics={TOPICS} />;
}
