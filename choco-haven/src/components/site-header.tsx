"use client";

import Image from "next/image";
import Link from "next/link";
import { usePathname } from "next/navigation";
import { useEffect, useState } from "react";
import { business, instagramHandle, instagramUrl, rememberScroll, whatsappLink } from "@/lib/menu";
import { ArrowUpRight, Close, Cube, Instagram, MenuIcon, Phone, WhatsApp } from "@/components/icons";

export function SiteHeader() {
  const pathname = usePathname();
  const [open, setOpen] = useState(false);
  const [scrolled, setScrolled] = useState(false);

  useEffect(() => {
    const onScroll = () => setScrolled(window.scrollY > 24);
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
    return () => window.removeEventListener("scroll", onScroll);
  }, []);

  useEffect(() => setOpen(false), [pathname]);

  if (pathname.startsWith("/3d-menu")) return null;

  return (
    <header className={`site-header${scrolled ? " is-scrolled" : ""}`}>
      <div className="nav-shell">
        <Link href="/" className="brand" aria-label={`${business.name} home`}>
          <Image src="/assets/enhanced/choco-haven-logo.png" alt="" width={48} height={48} loading="eager" fetchPriority="high" className="brand-mark" />
          <span className="brand-type">{business.shortName}<small>Bake Shop</small></span>
        </Link>

        <nav className="desktop-nav" aria-label="Primary navigation">
          <Link href="/#menu">Menu</Link>
          <Link href="/#instagram">Instagram</Link>
          <Link href="/#contact">Contact</Link>
          <Link href="/3d-menu" className="nav-3d" onClick={rememberScroll}><Cube size={17} /> View in 3D</Link>
        </nav>

        <div className="nav-actions">
          <a className="button button-small button-gold nav-order" href={whatsappLink()} target="_blank" rel="noreferrer">
            <WhatsApp size={17} /> <span>Order</span><ArrowUpRight size={15} />
          </a>
          <button className="icon-button mobile-toggle" type="button" aria-expanded={open} aria-controls="mobile-navigation" aria-label={open ? "Close navigation" : "Open navigation"} onClick={() => setOpen((value) => !value)}>
            {open ? <Close /> : <MenuIcon />}
          </button>
        </div>
      </div>

      {open && (
        <nav id="mobile-navigation" className="mobile-nav" aria-label="Mobile navigation">
          <Link href="/#menu" onClick={() => setOpen(false)}>Explore the menu<ArrowUpRight size={18} /></Link>
          <Link href="/3d-menu" onClick={() => { rememberScroll(); setOpen(false); }}><Cube size={18} /> View in 3D</Link>
          <Link href="/#instagram" onClick={() => setOpen(false)}>From Instagram<ArrowUpRight size={18} /></Link>
          <a href={instagramUrl} target="_blank" rel="noreferrer" onClick={() => setOpen(false)}><Instagram size={18} /> {instagramHandle}</a>
          <Link href="/#contact" onClick={() => setOpen(false)}>Contact<ArrowUpRight size={18} /></Link>
          <a href={`tel:${business.phoneHref}`}><Phone size={18} /> {business.phoneDisplay}</a>
        </nav>
      )}
    </header>
  );
}
