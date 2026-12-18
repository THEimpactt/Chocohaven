import type { Metadata, Viewport } from "next";
import "@fontsource/cormorant-garamond/400.css";
import "@fontsource/cormorant-garamond/400-italic.css";
import "@fontsource/cormorant-garamond/500.css";
import "@fontsource/cormorant-garamond/600.css";
import "@fontsource/dm-sans/400.css";
import "@fontsource/dm-sans/500.css";
import "@fontsource/dm-sans/600.css";
import "./globals.css";
import { SiteHeader } from "@/components/site-header";
import { business } from "@/lib/menu";

const siteUrl = process.env.NEXT_PUBLIC_SITE_URL?.replace(/\/$/, "");
const socialImage = siteUrl ? new URL("/assets/generated/menu/cake-lotus-cake.jpg", siteUrl).toString() : null;

export const metadata: Metadata = {
  metadataBase: siteUrl ? new URL(siteUrl) : undefined,
  alternates: siteUrl ? { canonical: "/" } : undefined,
  robots: siteUrl ? { index: true, follow: true } : { index: false, follow: false },
  title: { default: `${business.name} | Cakes & Desserts Menu`, template: `%s | ${business.shortName}` },
  description: "Browse the Choco Haven Bake Shop menu of cakes, cupcakes, brownies and desserts. Explore representative 3D models and order on WhatsApp.",
  applicationName: business.name,
  openGraph: {
    title: `${business.name} | Cakes & Desserts Menu`,
    description: "Explore the complete menu, view representative items in 3D, and send an order enquiry on WhatsApp.",
    type: "website",
    locale: "en_PK",
    url: siteUrl,
    images: socialImage ? [{ url: socialImage, width: 1920, height: 1080, alt: "Representative Lotus Cake with caramel drip in a dark cocoa studio" }] : undefined,
  },
  twitter: {
    card: "summary_large_image",
    title: `${business.name} | Cakes & Desserts Menu`,
    description: "Explore the complete Choco Haven menu and order on WhatsApp.",
    images: socialImage ? [socialImage] : undefined,
  },
  icons: { icon: "/assets/enhanced/choco-haven-logo.png" },
};

export const viewport: Viewport = {
  width: "device-width",
  initialScale: 1,
  viewportFit: "cover",
  themeColor: "#17110e",
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="en">
      <body>
        <a className="skip-link" href="#main-content">Skip to main content</a>
        <SiteHeader />
        {children}
      </body>
    </html>
  );
}
