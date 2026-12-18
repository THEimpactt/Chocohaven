"use client";

import Link from "next/link";
import { useEffect, useRef } from "react";
import gsap from "gsap";
import { ArrowRight, Cube } from "@/components/icons";
import { business, getItem, priceSummary, rememberScroll } from "@/lib/menu";
import { useReducedMotion } from "@/lib/use-reduced-motion";

const lotus = getItem("cake-lotus-cake")!;

/**
 * Cinematic hero led by a real local film (public/assets/hero/).
 * The clip is a seamless studio product loop over a representative Lotus
 * Cake still — slow push-in with travelling warm light, no hands, props,
 * text or morphing. Under `prefers-reduced-motion` the poster still is
 * shown and the video never autoplays. See docs/hero-video-production-brief.md
 * for the pending hands-on cake-making shoot specification.
 */
export function Hero() {
  const root = useRef<HTMLElement>(null);
  const reducedMotion = useReducedMotion();

  useEffect(() => {
    if (reducedMotion) return;
    const context = gsap.context(() => {
      gsap.fromTo(
        ".hero-reveal",
        { y: 26, opacity: 0 },
        { y: 0, opacity: 1, duration: 0.85, stagger: 0.09, ease: "power3.out", clearProps: "transform" },
      );
    }, root);
    return () => context.revert();
  }, [reducedMotion]);

  return (
    <section className="hero" ref={root} aria-labelledby="hero-title">
      <div className="hero-media" aria-hidden="true">
        <picture className="hero-poster-picture">
          <source media="(max-width: 760px)" srcSet="/assets/hero/lotus-hero-poster-mobile.webp" />
          <img className="hero-poster-img" src="/assets/hero/lotus-hero-poster.webp" alt="" fetchPriority="high" />
        </picture>
        {!reducedMotion && (
          <video
            className="hero-film"
            autoPlay
            muted
            loop
            playsInline
            preload="metadata"
            poster="/assets/hero/lotus-hero-poster.webp"
            disablePictureInPicture
          >
            <source media="(max-width: 760px)" src="/assets/hero/lotus-hero-film-mobile.mp4" type="video/mp4" />
            <source src="/assets/hero/lotus-hero-film.mp4" type="video/mp4" />
          </video>
        )}
        <div className="hero-shade" />
      </div>

      <div className="hero-copy">
        <p className="eyebrow hero-reveal">
          <span className="eyebrow-line" />
          {business.name}
        </p>
        <h1 id="hero-title" className="hero-reveal">
          A little celebration,
          <span className="script-line">in every slice.</span>
        </h1>
        <p className="hero-intro hero-reveal">
          Cakes, cupcakes, sundaes, donuts and brownies — made to crave. Browse all 81 items,
          turn your favourite over in 3D, and order on WhatsApp.
        </p>
        <div className="hero-actions hero-reveal">
          <Link href="#menu" className="button button-gold">
            Explore menu
            <ArrowRight size={19} />
          </Link>
          <Link href="/3d-menu?item=cake-lotus-cake" className="button button-outline-light" onClick={rememberScroll}>
            <Cube size={19} />
            View in 3D
          </Link>
        </div>
        <div className="hero-meta hero-reveal" aria-label="Catalogue facts">
          <span>
            <strong>81</strong> menu items
          </span>
          <i />
          <span>
            <strong>11</strong> categories
          </span>
          <i />
          <span>WhatsApp ordering</span>
        </div>
      </div>

      <div className="hero-featured hero-reveal">
        <div>
          <span>Featured from the menu</span>
          <strong>Lotus Cake</strong>
        </div>
        <p>{priceSummary(lotus).map((variant) => variant.display).join(" · ")}</p>
        <Link href="/3d-menu?item=cake-lotus-cake" className="hero-featured-link" onClick={rememberScroll}>
          <Cube size={16} />
          <span>Rotate it in 3D</span>
          <ArrowRight size={15} />
        </Link>
      </div>

      <a className="scroll-cue" href="#menu" aria-label="Scroll to the menu">
        <span>Scroll to explore</span>
        <i />
      </a>
    </section>
  );
}
