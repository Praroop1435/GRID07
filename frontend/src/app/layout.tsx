import type { Metadata } from "next";
import { Bebas_Neue, IBM_Plex_Mono } from "next/font/google";
import "./globals.css";

const bebas = Bebas_Neue({ 
  subsets: ["latin"], 
  weight: "400", 
  variable: "--font-bebas" 
});

const plexMono = IBM_Plex_Mono({ 
  subsets: ["latin"], 
  weight: ["400", "500", "600", "700"], 
  variable: "--font-plex" 
});

export const metadata: Metadata = {
  title: "GRID07 - AI Routing",
  description: "Cognitive Routing & RAG Architecture",
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en" className="bg-black">
      <body className={`${bebas.variable} ${plexMono.variable} font-mono bg-black text-white antialiased`}>
        {children}
      </body>
    </html>
  );
}
