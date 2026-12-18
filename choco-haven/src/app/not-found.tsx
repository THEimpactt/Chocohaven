import Link from "next/link";
import { ArrowLeft } from "@/components/icons";

export default function NotFound() {
  return <main id="main-content" className="not-found"><p className="eyebrow">404</p><h1>This page isn’t on the menu.</h1><Link className="button button-gold" href="/"><ArrowLeft size={18} />Back to Choco Haven</Link></main>;
}
