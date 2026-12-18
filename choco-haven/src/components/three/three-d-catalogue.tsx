"use client";

import dynamic from "next/dynamic";
import Image from "next/image";
import Link from "next/link";
import { useRouter, useSearchParams } from "next/navigation";
import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { ArrowLeft, ArrowRight, ArrowUpRight, Camera, Check, ChevronLeft, ChevronRight, Cube, Info, RotateLeft, RotateReset, RotateRight, WhatsApp, ZoomIn, ZoomOut } from "@/components/icons";
import { business, categories, getCategory, getItem, items, priceSummary, variantPrice, whatsappLink } from "@/lib/menu";
import type { ViewerActions } from "@/components/three/model-viewer";

const ModelViewer = dynamic(() => import("@/components/three/model-viewer").then((module) => module.ModelViewer), { ssr: false });

export function ThreeDCatalogue() {
  const router = useRouter();
  const searchParams = useSearchParams();
  const initial = getItem(searchParams.get("item")) ?? getItem("cake-lotus-cake")!;
  const [selectedId, setSelectedId] = useState(initial.id);
  const [activeCategory, setActiveCategory] = useState(initial.category);
  const [variantIndex, setVariantIndex] = useState(0);
  const [loaded, setLoaded] = useState(false);
  const [unavailable, setUnavailable] = useState(false);
  const [inView, setInView] = useState(true);
  const [pageVisible, setPageVisible] = useState(true);
  const viewerRef = useRef<HTMLDivElement>(null);
  const actionsRef = useRef<ViewerActions | null>(null);
  const selected = getItem(selectedId) ?? initial;
  const filtered = useMemo(() => items.filter((item) => item.category === activeCategory), [activeCategory]);
  const selectedIndex = Math.max(0, filtered.findIndex((item) => item.id === selected.id));
  const variant = selected.variants[Math.min(variantIndex, selected.variants.length - 1)];

  const selectItem = useCallback((id: string) => {
    const item = getItem(id);
    if (!item) return;
    setSelectedId(item.id);
    setActiveCategory(item.category);
    setVariantIndex(0);
    setLoaded(false);
    setUnavailable(false);
    router.replace(`/3d-menu?item=${item.id}`, { scroll: false });
  }, [router]);

  useEffect(() => {
    const fromUrl = getItem(searchParams.get("item"));
    if (fromUrl && fromUrl.id !== selectedId) {
      setSelectedId(fromUrl.id);
      setActiveCategory(fromUrl.category);
      setVariantIndex(0);
      setLoaded(false);
      setUnavailable(false);
    }
  }, [searchParams, selectedId]);

  useEffect(() => {
    setVariantIndex(0);
    document.title = `${selected.name} in 3D | ${business.shortName}`;
  }, [selected.id, selected.name]);

  useEffect(() => {
    const element = viewerRef.current;
    if (!element) return;
    const observer = new IntersectionObserver(([entry]) => setInView(entry.isIntersecting), { threshold: 0.05 });
    observer.observe(element);
    const onVisibility = () => setPageVisible(!document.hidden);
    document.addEventListener("visibilitychange", onVisibility);
    return () => { observer.disconnect(); document.removeEventListener("visibilitychange", onVisibility); };
  }, []);

  const onReady = useCallback(() => setLoaded(true), []);
  const onUnavailable = useCallback(() => { setUnavailable(true); setLoaded(false); }, []);

  const goBack = () => {
    if (window.sessionStorage.getItem("choco-haven-return-scroll")) router.back();
    else router.push("/#menu");
  };
  const previous = () => selectItem(filtered[(selectedIndex - 1 + filtered.length) % filtered.length].id);
  const next = () => selectItem(filtered[(selectedIndex + 1) % filtered.length].id);

  const onViewerKeyDown = (event: React.KeyboardEvent<HTMLDivElement>) => {
    const key = event.key.toLowerCase();
    if (["arrowleft", "arrowright", "+", "=", "-", "0", "r"].includes(key)) event.preventDefault();
    if (key === "arrowleft") actionsRef.current?.rotate(-1);
    if (key === "arrowright") actionsRef.current?.rotate(1);
    if (key === "+" || key === "=") actionsRef.current?.zoom(0.88);
    if (key === "-") actionsRef.current?.zoom(1.14);
    if (key === "0" || key === "r") actionsRef.current?.reset();
  };

  return (
    <main id="main-content" className="three-page">
      <header className="three-header">
        <button type="button" className="three-back" onClick={goBack} aria-label="Back to menu"><ArrowLeft size={19} /><span>Back to menu</span></button>
        <div className="three-title"><Cube size={19} /><span>3D Catalogue</span><small>Representative models</small></div>
        <a className="button button-small button-gold" href={whatsappLink()} target="_blank" rel="noreferrer"><WhatsApp size={17} /><span>Order</span><ArrowUpRight size={15} /></a>
      </header>

      <div className="three-category-tabs" role="group" aria-label="3D menu categories">
        {categories.map((category) => (
          <button type="button" key={category.id} className={activeCategory === category.id ? "is-active" : ""} aria-pressed={activeCategory === category.id} onClick={() => selectItem(items.find((item) => item.category === category.id)!.id)}>
            {category.name}<span>{items.filter((item) => item.category === category.id).length}</span>
          </button>
        ))}
      </div>

      <div className="three-layout">
        <aside className="three-item-panel" aria-label="Items in selected category">
          <div className="three-panel-heading"><span>{getCategory(activeCategory)?.name}</span><small>{filtered.length} items</small></div>
          <label className="three-mobile-select"><span>Choose an item</span><select value={selected.id} onChange={(event) => selectItem(event.target.value)}>{filtered.map((item) => <option key={item.id} value={item.id}>{item.name}</option>)}</select></label>
          <div className="three-item-list">
            {filtered.map((item) => (
              <button type="button" key={item.id} data-item-id={item.id} className={selected.id === item.id ? "is-selected" : ""} aria-pressed={selected.id === item.id} onClick={() => selectItem(item.id)}>
                <span>{item.name}<small>{priceSummary(item)[0].display}{item.variants.length > 1 ? ` +${item.variants.length - 1} size` : ""}</small></span>
                {selected.id === item.id && <Check size={16} />}
              </button>
            ))}
          </div>
        </aside>

        <section className="three-viewer-column" aria-label="Interactive model viewer">
          <div
            className="three-viewer"
            ref={viewerRef}
            tabIndex={0}
            onKeyDown={onViewerKeyDown}
            role="region"
            aria-label={`${selected.name} interactive 3D viewer. Drag to rotate, scroll to zoom. Keyboard: left and right arrows rotate, plus and minus zoom, R resets.`}
          >
            <div className="three-poster" style={{ opacity: loaded && !unavailable ? 0 : 1 }}>
              <Image key={selected.poster} src={selected.poster} alt={`Static representative preview of ${selected.name}`} fill sizes="(max-width: 900px) 96vw, 52vw" priority />
            </div>
            <div className="three-canvas" style={{ opacity: loaded && !unavailable ? 1 : 0 }}>
              <ModelViewer key={selected.id} item={selected} onReady={onReady} onUnavailable={onUnavailable} actionsRef={actionsRef} active={inView && pageVisible && !unavailable} />
            </div>
            <div className="three-model-badge"><Cube size={15} />{unavailable ? "Static preview" : "Interactive 3D · representative model"}</div>
            {!loaded && !unavailable && <div className="three-loading" role="status"><span className="spinner" />Loading {selected.name}…</div>}
            {unavailable && <div className="three-fallback" role="status"><Info size={20} /><p><strong>3D is unavailable in this browser.</strong><br />You can still view the representative image, browse every item and order on WhatsApp.</p></div>}
            <div className="three-toolbar" role="group" aria-label="3D camera controls">
              <button type="button" onClick={() => actionsRef.current?.rotate(-1)} disabled={unavailable} aria-label="Rotate model left" title="Rotate left (Left arrow)"><RotateLeft size={19} /></button>
              <button type="button" onClick={() => actionsRef.current?.rotate(1)} disabled={unavailable} aria-label="Rotate model right" title="Rotate right (Right arrow)"><RotateRight size={19} /></button>
              <button type="button" onClick={() => actionsRef.current?.zoom(0.88)} disabled={unavailable} aria-label="Zoom in" title="Zoom in (+)"><ZoomIn size={19} /></button>
              <button type="button" onClick={() => actionsRef.current?.zoom(1.14)} disabled={unavailable} aria-label="Zoom out" title="Zoom out (-)"><ZoomOut size={19} /></button>
              <button type="button" onClick={() => actionsRef.current?.reset()} disabled={unavailable} aria-label="Reset camera" title="Reset camera (R)"><RotateReset size={19} /><span>Reset</span></button>
            </div>
          </div>
          <div className="three-viewer-footer">
            <p>Drag to rotate · Scroll or pinch to zoom · Right-drag to pan</p>
            <div><button type="button" onClick={previous} aria-label={`Previous item in ${getCategory(activeCategory)?.name}`}><ChevronLeft size={18} /><span>Previous</span></button><span>{selectedIndex + 1} / {filtered.length}</span><button type="button" onClick={next} aria-label={`Next item in ${getCategory(activeCategory)?.name}`}><span>Next</span><ChevronRight size={18} /></button></div>
          </div>
        </section>

        <aside className="three-details-panel" aria-live="polite">
          <p className="eyebrow">{getCategory(selected.category)?.name}</p>
          <h1>{selected.name}</h1>
          <div className="three-price-options">
            {selected.variants.map((option, index) => (
              <button type="button" key={option.label || "price"} className={index === variantIndex ? "is-selected" : ""} aria-pressed={index === variantIndex} onClick={() => setVariantIndex(index)}>
                <span>{option.label || "Listed price"}</span><strong>{variantPrice(option)}</strong>
              </button>
            ))}
          </div>
          <div className="three-detail-note"><Info size={17} /><p>This is a procedural representative model, not a verified depiction of the exact product. Confirm design, ingredients, availability and price with the shop.</p></div>
          <a className="button button-gold" href={whatsappLink(selected, variant)} target="_blank" rel="noreferrer"><WhatsApp size={19} />Order this item<ArrowUpRight size={17} /></a>
          <Link className="button button-outline" href={`/#item-${selected.id}`} onClick={() => window.sessionStorage.removeItem("choco-haven-return-scroll")}><Camera size={18} />Photo & details</Link>
          <p className="three-order-note">WhatsApp opens a prefilled enquiry. The shop confirms the order.</p>
          <div className="three-keyboard-help"><strong>Keyboard</strong><span>← → rotate</span><span>+ − zoom</span><span>R reset</span></div>
        </aside>
      </div>
    </main>
  );
}
