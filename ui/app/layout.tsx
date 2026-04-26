import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "Critical Minerals Supply Risk",
  description: "HHI + dependency-graph + substitution-path explorer for 12 critical minerals.",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
