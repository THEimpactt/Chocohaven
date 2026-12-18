import type { Metadata } from "next";
import { Suspense } from "react";
import { Cube } from "@/components/icons";
import { ThreeDCatalogue } from "@/components/three/three-d-catalogue";

const siteUrl = process.env.NEXT_PUBLIC_SITE_URL?.replace(/\/$/, "");

export const metadata: Metadata = {
  title: "3D Menu",
  description: "Browse every Choco Haven menu category and inspect representative interactive 3D cake and dessert models.",
  alternates: siteUrl ? { canonical: "/3d-menu" } : undefined,
  openGraph: {
    title: "3D Menu | Choco Haven",
    description: "Browse every Choco Haven menu category and inspect representative interactive 3D cake and dessert models.",
    url: siteUrl ? `${siteUrl}/3d-menu` : undefined,
  },
};

function ViewerLoading() {
  return <main id="main-content" className="three-route-loading" role="status"><Cube size={30} /><span className="spinner" /><p>Opening the 3D catalogue…</p></main>;
}

export default function ThreeDMenuPage() {
  return <Suspense fallback={<ViewerLoading />}><ThreeDCatalogue /></Suspense>;
}
