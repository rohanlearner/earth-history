import { NextRequest, NextResponse } from "next/server";

// Protects every page and API route except the login flow + static assets.
// Auth = an httpOnly cookie whose value matches ADMIN_PASSWORD (set at login).
export function middleware(req: NextRequest) {
  const { pathname } = req.nextUrl;
  const open =
    pathname.startsWith("/login") ||
    pathname.startsWith("/api/login") ||
    pathname.startsWith("/_next") ||
    pathname === "/favicon.ico";
  if (open) return NextResponse.next();

  const cookie = req.cookies.get("eh_auth")?.value;
  if (cookie && cookie === process.env.ADMIN_PASSWORD) return NextResponse.next();

  if (pathname.startsWith("/api/")) {
    return new NextResponse(JSON.stringify({ error: "unauthorized" }), {
      status: 401,
      headers: { "content-type": "application/json" },
    });
  }
  return NextResponse.redirect(new URL("/login", req.url));
}

export const config = {
  matcher: ["/((?!_next/static|_next/image|favicon.ico).*)"],
};
