"use client";

import Image from "next/image";
import Link from "next/link";
import { useEffect, useMemo, useRef, useState } from "react";
import gsap from "gsap";
import { ArrowUpRight, Close, Cube, Info, Search, WhatsApp } from "@/components/icons";
import { ProductDialog } from "@/components/product-dialog";
import { business, categories, items, priceSummary, rememberScroll, restoreRememberedScroll, whatsappLink, type MenuItem } from "@/lib/menu";
import { useReducedMotion } from "@/lib/use-reduced-motion";

function ProductCard({ item, index, onSelect }: { item: MenuItem; index: number; onSelect: (item: MenuItem) => void }) {
  const [loaded, setLoaded] = useState(false);
  const prices = priceSummary(item);
  return (
    <article className="product-card" id={`item-${item.id}`}>
      <button type="button" className={`product-image-button${loaded ? " is-loaded" : ""}`} onClick={() => onSelect(item)} aria-label={`View details for ${item.name}`}>
        <span className="image-loader" aria-hidden="true" />
        <Image
          src={item.image}
          alt={`Representative visual of ${item.name}`}
          fill
          sizes="(max-width: 420px) 92vw, (max-width: 760px) 46vw, (max-width: 1100px) 30vw, 23vw"
          loading={index < 4 ? "eager" : "lazy"}
          onLoad={() => setLoaded(true)}
          className="product-image"
        />
        <span className="image-action">View details<ArrowUpRight size={16} /></span>
      </button>
      <div className="product-footer">
        <button type="button" className="product-name" onClick={() => onSelect(item)}>{item.name}</button>
        <div className="product-prices">
          {prices.map((variant) => <span key={variant.label || "price"}>{variant.display}</span>)}
        </div>
        <div className="product-actions">
          <button type="button" className="card-text-button" onClick={() => onSelect(item)}>Details<ArrowUpRight size={14} /></button>
          <Link href={`/3d-menu?item=${item.id}`} className="card-text-button" onClick={rememberScroll} aria-label={`View ${item.name} in 3D`}><Cube size={15} />3D</Link>
          <a href={whatsappLink(item, item.variants[0])} target="_blank" rel="noreferrer" className="card-order-button" aria-label={`Order ${item.name} on WhatsApp`}><WhatsApp size={17} /></a>
        </div>
      </div>
    </article>
  );
}

export function MenuCatalogue() {
  const root = useRef<HTMLElement>(null);
  const reducedMotion = useReducedMotion();
  const [activeCategory, setActiveCategory] = useState("all");
  const [query, setQuery] = useState("");
  const [selected, setSelected] = useState<MenuItem | null>(null);

  const filtered = useMemo(() => {
    const needle = query.trim().toLocaleLowerCase();
    return items.filter((item) => {
      const inCategory = activeCategory === "all" || item.category === activeCategory;
      return inCategory && (!needle || item.name.toLocaleLowerCase().includes(needle));
    });
  }, [activeCategory, query]);

  useEffect(() => {
    if (window.sessionStorage.getItem("choco-haven-return-scroll") !== null) restoreRememberedScroll();
  }, []);

  useEffect(() => {
    if (reducedMotion || !root.current) return;
    const context = gsap.context(() => {
      const cards = gsap.utils.toArray<HTMLElement>(".product-card").slice(0, 30);
      if (cards.length) gsap.fromTo(cards, { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: 0.34, stagger: 0.012, ease: "power2.out", clearProps: "opacity,transform" });
    }, root);
    return () => context.revert();
  }, [activeCategory, query, reducedMotion]);

  const activeName = activeCategory === "all" ? "the full menu" : categories.find((category) => category.id === activeCategory)?.name;

  return (
    <section className="menu-section" id="menu" ref={root} aria-labelledby="menu-title">
      <div className="section-heading">
        <div><p className="eyebrow"><span className="eyebrow-line" />The full menu</p><h2 id="menu-title">Find your next <em>favorite.</em></h2></div>
        <p>Cakes, cupcakes, desserts and more—all in one place.</p>
      </div>

      <div className="menu-tools">
        <div className="category-tabs" role="group" aria-label="Filter menu by category">
          <button type="button" className={activeCategory === "all" ? "is-active" : ""} aria-pressed={activeCategory === "all"} onClick={() => { setActiveCategory("all"); setQuery(""); }}>All <span>81</span></button>
          {categories.map((category) => (
            <button type="button" key={category.id} className={activeCategory === category.id ? "is-active" : ""} aria-pressed={activeCategory === category.id} onClick={() => { setActiveCategory(category.id); setQuery(""); }}>
              {category.name}<span>{items.filter((item) => item.category === category.id).length}</span>
            </button>
          ))}
        </div>
        <div className="menu-search-row">
          <label className="search-field">
            <span className="sr-only">Search {activeName}</span>
            <Search size={19} />
            <input type="search" value={query} onChange={(event) => setQuery(event.target.value)} placeholder={`Search ${activeName}…`} autoComplete="off" />
            {query && <button type="button" onClick={() => setQuery("")} aria-label="Clear search"><Close size={17} /></button>}
          </label>
          <p aria-live="polite">Showing <strong>{filtered.length}</strong> of {items.length} items</p>
        </div>
      </div>

      <p className="menu-notice"><Info size={17} /><span><strong>Representative visuals:</strong> AI images and 3D renders may not match the exact item. Confirm design, ingredients, availability and price on WhatsApp.</span></p>

      {filtered.length > 0 ? (
        <div className="product-grid" data-grid>
          {filtered.map((item, index) => <ProductCard key={item.id} item={item} index={index} onSelect={setSelected} />)}
        </div>
      ) : (
        <div className="empty-state" role="status">
          <Search size={28} /><h3>No items found</h3><p>Try another name or browse all {items.length} menu items.</p>
          <button type="button" className="button button-outline" onClick={() => { setQuery(""); setActiveCategory("all"); }}>Clear filters</button>
        </div>
      )}
      <ProductDialog item={selected} onClose={() => setSelected(null)} />
    </section>
  );
}
