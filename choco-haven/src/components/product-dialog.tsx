"use client";

import Image from "next/image";
import Link from "next/link";
import { useEffect, useRef, useState } from "react";
import { ArrowUpRight, Close, Cube, Info, WhatsApp } from "@/components/icons";
import { business, getCategory, priceSummary, rememberScroll, variantPrice, whatsappLink, type MenuItem } from "@/lib/menu";

export function ProductDialog({ item, onClose }: { item: MenuItem | null; onClose: () => void }) {
  const dialog = useRef<HTMLDialogElement>(null);
  const [variantIndex, setVariantIndex] = useState(0);

  useEffect(() => setVariantIndex(0), [item?.id]);
  useEffect(() => {
    const element = dialog.current;
    if (!element) return;
    if (item && !element.open) element.showModal();
    if (!item && element.open) element.close();
  }, [item]);

  const variant = item?.variants[Math.min(variantIndex, (item?.variants.length ?? 1) - 1)];

  return (
    <dialog
      ref={dialog}
      className="product-dialog"
      aria-labelledby="product-dialog-title"
      onCancel={(event) => { event.preventDefault(); onClose(); }}
      onClick={(event) => { if (event.target === event.currentTarget) onClose(); }}
    >
      {item && (
        <div className="dialog-panel">
          <button type="button" className="icon-button dialog-close" onClick={onClose} aria-label="Close product details"><Close /></button>
          <div className="dialog-image">
            <Image src={item.image} alt={`Representative visual of ${item.name}`} fill sizes="(max-width: 760px) 92vw, 46vw" />
            <span>Representative visual</span>
          </div>
          <div className="dialog-content">
            <p className="eyebrow">{getCategory(item.category)?.name}</p>
            <h2 id="product-dialog-title">{item.name}</h2>

            {item.variants.length > 1 ? (
              <fieldset className="variant-picker">
                <legend>Choose a size</legend>
                {item.variants.map((option, index) => (
                  <label key={option.label} className={index === variantIndex ? "is-selected" : ""}>
                    <input type="radio" name={`variant-${item.id}`} value={option.label} checked={index === variantIndex} onChange={() => setVariantIndex(index)} />
                    <span>{option.label}</span><strong>{variantPrice(option)}</strong>
                  </label>
                ))}
              </fieldset>
            ) : (
              <div className="dialog-single-price">
                <span>{item.variants[0].label || "Listed price"}</span>
                <strong>{variantPrice(item.variants[0])}</strong>
              </div>
            )}

            <div className="dialog-note"><Info size={18} /><p>Images and models are representative. Confirm the actual design, ingredients, availability and price with the shop.</p></div>
            <div className="dialog-actions">
              <a className="button button-gold" href={whatsappLink(item, variant)} target="_blank" rel="noreferrer"><WhatsApp size={19} />Order on WhatsApp<ArrowUpRight size={17} /></a>
              <Link className="button button-outline-dark" href={`/3d-menu?item=${item.id}`} onClick={() => { rememberScroll(); onClose(); }}><Cube size={19} />View this item in 3D</Link>
            </div>
            <p className="dialog-order-note">WhatsApp opens a prefilled enquiry. Your order is confirmed only by the shop.</p>
          </div>
        </div>
      )}
    </dialog>
  );
}
