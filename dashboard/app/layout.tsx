import "./globals.css";
import type { Metadata } from "next";

export const metadata: Metadata = {
  title: "Earth History — Control Panel",
  description: "Queue and manage daily Earth-history videos",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
