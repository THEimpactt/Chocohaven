import Image from "next/image";
import Link from "next/link";
import { ArrowRight, ArrowUpRight, Cube } from "@/components/icons";
import { getItem, priceSummary, rememberScroll, type MenuItem } from "@/lib/menu";

type Tile = {
  image: string;
  alt: string;
  kicker: string;
  titleTop: string;
  titleScript: string;
  note: string;
  itemId?: string;
  itemLabel?: string;
};

/**
 * Editorial signature tiles built from the shop's own Instagram creatives
 * (cropped derivatives in public/assets/instagram/). Each tile links to the
 * closest menu item / its 3D view; coverage is recorded in
 * docs/instagram-product-reference-matrix.csv — a tile is a brand reference,
 * not a claim that the photograph is that exact serving.
 */
const FEATURED: Tile = {
  image: "/assets/instagram/lotus-heaven.webp",
  alt: "Choco Haven Lotus cake with caramel drip and a slice served beside it",
  kicker: "From Instagram",
  titleTop: "A slice of",
  titleScript: "Lotus Heaven",
  note: "Signature Lotus drip over soft sponge.",
  itemId: "cake-lotus-cake",
  itemLabel: "Lotus Cake",
};

const SIDE_TILES: Tile[] = [
  {
    image: "/assets/instagram/pistachio-cake.webp",
    alt: "Choco Haven pistachio cake covered in chopped pistachios on a cake stand",
    kicker: "Nutty indulgence",
    titleTop: "Pistachio",
    titleScript: "Cake",
    note: "A nutty indulgence in every bite.",
    itemId: "cake-pistachio-three-milk-cake",
    itemLabel: "Pistachio three milk cake",
  },
  {
    image: "/assets/instagram/red-velvet-cookie.webp",
    alt: "Two freshly baked red velvet cookies with white chocolate chips on a plate",
    kicker: "Freshly baked",
    titleTop: "Red Velvet",
    titleScript: "Cookie",
    note: "Rich and decadent, soft baked.",
    itemId: "cookie-red-velvet",
    itemLabel: "Red velvet cookie",
  },
];

const ROW_TILES: Tile[] = [
  {
    image: "/assets/instagram/cupcakes-made-to-crave.webp",
    alt: "Four Choco Haven cupcakes including red velvet and caramel on a wooden board",
    kicker: "Made to crave",
    titleTop: "Cupcakes",
    titleScript: "made to crave",
    note: "Little treats, big happiness.",
    itemId: "cupcake-red-velvet",
    itemLabel: "Red Velvet cupcake",
  },
  {
    image: "/assets/instagram/donuts-crave.webp",
    alt: "A tray of six glazed mini donuts with chocolate drizzle, cookie crumb and nut toppings",
    kicker: "Donut worry",
    titleTop: "Donuts",
    titleScript: "you'll crave",
    note: "Glazed, drizzled and crumb-coated.",
    itemId: "donut-oreo",
    itemLabel: "Oreo donut",
  },
  {
    image: "/assets/instagram/daily-dose-sundae.webp",
    alt: "A layered red velvet sundae cup with strawberries and chocolate chips",
    kicker: "Your daily dose",
    titleTop: "Dose of",
    titleScript: "Sundae",
    note: "A little sweetness, a lot of happiness.",
    itemId: "sundae-red-velvet",
    itemLabel: "Red velvet sundae",
  },
];

function TileCard({ tile, large = false }: { tile: Tile; large?: boolean }) {
  const item: MenuItem | undefined = tile.itemId ? getItem(tile.itemId) : undefined;
  const price = item ? priceSummary(item)[0]?.display : undefined;
  return (
    <article className={`signature-tile${large ? " signature-tile-large" : ""}`}>
      <div className="signature-tile-image">
        <Image src={tile.image} alt={tile.alt} fill sizes={large ? "(max-width: 900px) 94vw, 58vw" : "(max-width: 760px) 92vw, 34vw"} loading="lazy" />
      </div>
      <div className="signature-tile-caption">
        <div>
          <p className="signature-kicker">{tile.kicker}</p>
          <h3>
            {tile.titleTop} <span className="script-inline">{tile.titleScript}</span>
          </h3>
          <p className="signature-note">{tile.note}</p>
        </div>
        {item && (
          <div className="signature-tile-actions">
            <span className="signature-item">
              {tile.itemLabel}
              {price ? <small>{price}</small> : null}
            </span>
            <Link href={`/#item-${item.id}`} className="signature-link">
              View item
              <ArrowUpRight size={15} />
            </Link>
            <Link href={`/3d-menu?item=${item.id}`} className="signature-link" onClick={rememberScroll}>
              <Cube size={15} />
              3D
            </Link>
          </div>
        )}
      </div>
    </article>
  );
}

export function SignatureEdits() {
  return (
    <section className="signature-section" aria-labelledby="signature-title">
      <div className="section-heading signature-heading">
        <div>
          <p className="eyebrow eyebrow-dark">
            <span className="eyebrow-line" />
            Signature edits
          </p>
          <h2 id="signature-title">
            Made to <span className="script-inline script-lg">crave</span>
          </h2>
        </div>
        <p>
          The cakes and bakes our Instagram keeps coming back to — photographed by the shop,
          served here with a route to the full menu and its 3D catalogue.
        </p>
      </div>

      <div className="signature-grid">
        <TileCard tile={FEATURED} large />
        <div className="signature-stack">
          {SIDE_TILES.map((tile) => (
            <TileCard key={tile.image} tile={tile} />
          ))}
        </div>
      </div>
      <div className="signature-row">
        {ROW_TILES.map((tile) => (
          <TileCard key={tile.image} tile={tile} />
        ))}
      </div>

      <p className="signature-footnote">
        <ArrowRight size={15} />
        Instagram photography is a design reference — serving, decoration and availability are
        confirmed with the shop when you order.
      </p>
    </section>
  );
}
