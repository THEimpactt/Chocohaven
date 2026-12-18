import { ArrowUpRight, Instagram, Phone, WhatsApp } from "@/components/icons";
import { business, instagramHandle, instagramUrl, whatsappLink } from "@/lib/menu";

export function OrderContact() {
  return (
    <section className="order-section" id="contact" aria-labelledby="order-title">
      <div className="order-panel">
        <div>
          <p className="eyebrow">
            <span className="eyebrow-line" />
            Order directly
          </p>
          <h2 id="order-title">
            Your order starts
            <span className="script-line script-line-light">with a message.</span>
          </h2>
        </div>
        <div className="order-content">
          <p>
            Send your item and size on WhatsApp — the shop will confirm availability, the actual
            design, ingredients and the total. New bakes and weekend specials land on Instagram first.
          </p>
          <div className="order-actions">
            <a className="button button-gold" href={whatsappLink()} target="_blank" rel="noreferrer">
              <WhatsApp size={20} />
              Chat on WhatsApp
              <ArrowUpRight size={18} />
            </a>
            <a className="button button-outline-light" href={`tel:${business.phoneHref}`}>
              <Phone size={19} />
              Call the shop
            </a>
          </div>
          <a className="order-number" href={`tel:${business.phoneHref}`}>
            {business.phoneDisplay}
            <ArrowUpRight size={17} />
          </a>
          <a className="order-instagram" href={instagramUrl} target="_blank" rel="noreferrer">
            <Instagram size={17} />
            {instagramHandle}
            <ArrowUpRight size={14} />
          </a>
          <small>No checkout or payment is taken on this website. An enquiry is not a confirmed order.</small>
        </div>
      </div>
    </section>
  );
}
