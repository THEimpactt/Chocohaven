import Image from "next/image";
import { ArrowUpRight, Camera, Instagram } from "@/components/icons";
import { instagramHandle, instagramUrl } from "@/lib/menu";

const POSTS: { image: string; alt: string; title: string; date: string }[] = [
  { image: "/assets/instagram/chocolate-web-cake.webp", alt: "White cake with a chocolate web pattern and chocolate shavings on a cake stand", title: "A Web of Chocolate Delight", date: "December 9" },
  { image: "/assets/instagram/chocolate-filled-bliss.webp", alt: "Chocolate-filled croissant dusted with sugar beside a cup of coffee", title: "Chocolate-Filled Bliss", date: "December 4" },
  { image: "/assets/instagram/daily-dose-sundae.webp", alt: "Layered daily dose of sundae cup with red velvet layers and strawberries", title: "Your Daily Dose of Sundae", date: "November 30" },
  { image: "/assets/instagram/red-velvet-cupcake-special.webp", alt: "Red velvet cupcake with white frosting and red crumb on top", title: "Why Every Bite Feels Special", date: "November 26" },
  { image: "/assets/instagram/glaze-of-donut-heaven.webp", alt: "Four glazed mini donuts on small white stands", title: "A Little Glaze of Donut Heaven", date: "November 17" },
  { image: "/assets/instagram/unlimited-happiness-cake.webp", alt: "Dark chocolate cake with pistachio crumb border and a slice cut out", title: "Secret to Unlimited Happiness", date: "November 2" },
  { image: "/assets/instagram/kitkat-cake.webp", alt: "Glossy chocolate cake topped with wafer fingers arranged in a star", title: "KitKat lovers, this one's for you", date: "Reel" },
  { image: "/assets/instagram/problems-and-solutions.webp", alt: "Your problems and our solutions illustration matching bad days with cake, donuts, cookies and cupcakes", title: "Bad day? Sweet fix", date: "October 24" },
  { image: "/assets/instagram/lotus-love-slice.webp", alt: "Slice of Lotus cake with caramel sauce dripping down the layers", title: "Lotus Love in Every Bite", date: "October 3" },
  { image: "/assets/instagram/molten-chocolate-heaven.webp", alt: "Molten chocolate cupcake broken open with chocolate flowing from the centre", title: "Break Into Chocolate Heaven", date: "September 28" },
  { image: "/assets/instagram/coffee-and-croissant.webp", alt: "Tray held with freshly brewed coffee and a chocolate croissant", title: "Make Every Moment a Little Sweeter", date: "November 7" },
  { image: "/assets/instagram/art-of-perfect-baking.webp", alt: "Golden topped cake presented on a lace-edged cake stand", title: "The Art of Perfect Baking", date: "September 18" },
];

/**
 * The shop's Instagram feed, presented as the site's gallery. Images are
 * cropped derivatives of owner-supplied screenshots (see
 * docs/instagram-asset-inventory.csv); every tile links to the live profile.
 */
export function CounterGallery() {
  return (
    <section className="instagram-section" id="instagram" aria-labelledby="instagram-title">
      <div className="section-heading">
        <div>
          <p className="eyebrow eyebrow-dark">
            <span className="eyebrow-line" />
            From Instagram
          </p>
          <h2 id="instagram-title">
            Sweetest moments, <span className="script-inline">first.</span>
          </h2>
        </div>
        <p>
          <a className="inline-ig-link" href={instagramUrl} target="_blank" rel="noreferrer">
            <Instagram size={17} /> {instagramHandle}
            <ArrowUpRight size={15} />
          </a>
          <span>Fresh bakes, new flavours and the counter as it happens.</span>
        </p>
      </div>

      <ul className="ig-rail">
        {POSTS.map((post) => (
          <li key={post.image}>
            <a className="ig-tile" href={instagramUrl} target="_blank" rel="noreferrer">
              <span className="ig-tile-image">
                <Image src={post.image} alt={post.alt} fill sizes="(max-width: 760px) 72vw, 300px" loading="lazy" />
              </span>
              <span className="ig-tile-meta">
                <strong>{post.title}</strong>
                <small>
                  {instagramHandle} · {post.date}
                </small>
              </span>
            </a>
          </li>
        ))}
      </ul>

      <figure className="counter-wide">
        <div className="counter-wide-image">
          <Image src="/assets/optimized/display-case.webp" alt="Choco Haven display counter with assorted cakes" fill sizes="(max-width: 900px) 94vw, 92vw" loading="lazy" />
        </div>
        <figcaption>
          <Camera size={17} />
          <span>The counter, up close</span>
          <small>Supplied shop photograph · designs and availability can vary — confirm when you order</small>
        </figcaption>
      </figure>
    </section>
  );
}
