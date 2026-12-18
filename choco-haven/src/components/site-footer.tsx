import Image from "next/image";
import Link from "next/link";
import { ArrowUpRight, Instagram, Phone, WhatsApp } from "@/components/icons";
import { business, instagramHandle, instagramUrl, whatsappLink } from "@/lib/menu";

export function SiteFooter() {
  return (
    <footer className="site-footer">
      <div className="footer-main">
        <Link href="/" className="brand footer-brand" aria-label={`${business.name} home`}>
          <Image src="/assets/enhanced/choco-haven-logo.png" alt="" width={54} height={54} className="brand-mark" />
          <span className="brand-type">
            {business.shortName}
            <small>Bake Shop</small>
          </span>
        </Link>
        <nav aria-label="Footer navigation">
          <Link href="/#menu">Menu</Link>
          <Link href="/#instagram">Instagram</Link>
          <Link href="/#contact">Contact</Link>
        </nav>
        <div className="footer-contact">
          <a href={whatsappLink()} target="_blank" rel="noreferrer">
            <WhatsApp size={17} />
            WhatsApp
            <ArrowUpRight size={14} />
          </a>
          <a href={`tel:${business.phoneHref}`}>
            <Phone size={17} />
            {business.phoneDisplay}
          </a>
          <a href={instagramUrl} target="_blank" rel="noreferrer">
            <Instagram size={17} />
            {instagramHandle}
            <ArrowUpRight size={14} />
          </a>
        </div>
      </div>
      <div className="footer-bottom">
        <span>© {new Date().getFullYear()} {business.name}</span>
        <span>Prices and availability must be confirmed with the shop.</span>
      </div>
    </footer>
  );
}
