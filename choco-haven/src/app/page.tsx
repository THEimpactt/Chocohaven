import { CounterGallery } from "@/components/counter-gallery";
import { Hero } from "@/components/hero";
import { MenuCatalogue } from "@/components/menu-catalogue";
import { SignatureEdits } from "@/components/signature-edits";
import { OrderContact } from "@/components/order-contact";
import { SiteFooter } from "@/components/site-footer";
import { business, categories, items } from "@/lib/menu";

export default function HomePage() {
  const structuredData = {
    "@context": "https://schema.org",
    "@type": "Bakery",
    name: business.name,
    telephone: business.phoneHref,
    hasMenu: {
      "@type": "Menu",
      name: `${business.name} Menu`,
      hasMenuSection: categories.map((category) => ({
        "@type": "MenuSection",
        name: category.name,
        hasMenuItem: items.filter((item) => item.category === category.id).map((item) => ({ "@type": "MenuItem", name: item.name })),
      })),
    },
  };

  return (
    <>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(structuredData).replace(/</g, "\\u003c") }} />
      <main id="main-content">
        <Hero />
        <MenuCatalogue />
        <CounterGallery />
        <OrderContact />
      </main>
      <SiteFooter />
    </>
  );
}
