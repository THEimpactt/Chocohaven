import rawMenu from "@/data/menu.json";

export type Variant = { label: string; amount: number };
export type MenuItem = {
  id: string;
  category: string;
  name: string;
  sourceSerial: string;
  variants: Variant[];
  image: string;
  imageSource: string;
  imageStatus: string;
  poster: string;
  posterSource: string;
  model: string;
  modelStatus: string;
  sourceFile: string;
  visualReview: string;
  visual: {
    shape: string;
    baseColor: string;
    accentColor: string;
    topping: string;
    prompt: string;
    reference: string;
  };
};
export type Category = { id: string; name: string; sourceFile: string };
export type MenuData = {
  business: {
    name: string;
    shortName: string;
    phoneDisplay: string;
    phoneHref: string;
    whatsapp: string;
    currency: string;
    currencyNote: string;
    imageNotice: string;
    assetCoverage: {
      menuItems: number;
      aiPhotosInWorkingCatalogue: number;
      proceduralRendersInWorkingCatalogue: number;
      renderPosters: number;
      glbModels: number;
      aiPhotographyPending: number;
    };
  };
  categories: Category[];
  items: MenuItem[];
};

export const menuData = rawMenu as MenuData;
export const business = menuData.business;

/** Owner-supplied Instagram profile (canonical URL, no tracking parameter). */
export const instagramUrl = "https://www.instagram.com/choco_haven_bakeshop/";
export const instagramHandle = "@choco_haven_bakeshop";
export const categories = menuData.categories;
export const items = menuData.items;

export function getItem(id: string | null | undefined) {
  return items.find((item) => item.id === id);
}

export function getCategory(id: string) {
  return categories.find((category) => category.id === id);
}

export function formatPrice(amount: number) {
  return new Intl.NumberFormat("en-PK", { maximumFractionDigits: 0 }).format(amount);
}

export function variantPrice(variant: Variant) {
  return `${business.currency} ${formatPrice(variant.amount)}`;
}

export function priceSummary(item: MenuItem) {
  return item.variants.map((variant) => ({
    ...variant,
    display: variant.label ? `${variant.label} · ${variantPrice(variant)}` : variantPrice(variant),
  }));
}

export function whatsappLink(item?: MenuItem, variant?: Variant) {
  const message = item
    ? `Hello ${business.name}, I’d like to order:\n• ${item.name}${variant?.label ? ` — ${variant.label}` : ""}${variant ? ` — ${variantPrice(variant)}` : ""}\n\nPlease confirm availability, the actual design, ingredients and the total. Thank you.`
    : `Hello ${business.name}, I’d like to ask about ordering from your menu. Please share availability and ordering details. Thank you.`;
  return `https://wa.me/${business.whatsapp}?text=${encodeURIComponent(message)}`;
}

export function rememberScroll() {
  if (typeof window !== "undefined") {
    window.sessionStorage.setItem("choco-haven-return-scroll", String(window.scrollY));
  }
}

export function restoreRememberedScroll() {
  if (typeof window === "undefined") return;
  const value = window.sessionStorage.getItem("choco-haven-return-scroll");
  if (!value) return;
  window.sessionStorage.removeItem("choco-haven-return-scroll");
  const top = Number(value);
  if (!Number.isFinite(top)) return;
  window.requestAnimationFrame(() => {
    window.setTimeout(() => {
      const root = document.documentElement;
      const previousBehavior = root.style.scrollBehavior;
      root.style.scrollBehavior = "auto";
      window.scrollTo({ top, behavior: "auto" });
      root.style.scrollBehavior = previousBehavior;
    }, 80);
  });
}
