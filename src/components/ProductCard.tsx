import { Link } from "react-router-dom";
import { useState } from "react";
import { LazyImage } from "@/components/LazyImage";

export interface Product {
  id: string;
  title: string;
  price: number;
  oldPrice?: number;
  image: string;
  /** All photos; the card falls back to the next one if the first fails to load. */
  images?: string[];
  campus: string;
  badge?: "SALE" | "NEW" | "HOT" | "FREE";
  rating?: number;
  sold?: number;
  location?: { lat: number; lng: number };
  /** OEM/aftermarket part number, e.g. "LR051626". */
  partNumber?: string;
  /** Vehicle model(s) this part fits, e.g. "Land Rover: Defender, Discovery" or "Jaguar: All models". */
  fitment?: string;
  /** Exactly where on the vehicle the part is fitted, e.g. "Front Left". */
  position?: string;
  /** True for a routine service/consumable item with an expected wear interval. */
  isWearItem?: boolean;
  /** Set when sourced on order from a dropship supplier — different delivery
   * timeline than stock already in hand, so it's called out distinctly
   * rather than presented the same as a same-day-available item. */
  shippingNote?: string;
}

// Laid out like a parts catalogue listing (Beta Logic style): flat, no card
// shadow or border - photo, name, a small part-number/position tag row, a
// plain "Fits" line, then the price. Tap anywhere to open the product.
export const ProductCard = ({ p, priority = false }: { p: Product; priority?: boolean }) => {
  const [photoFailed, setPhotoFailed] = useState(false);
  // A crossed-out price is only ever a REAL original price; nothing is invented.
  const hasWas = !!p.oldPrice && p.oldPrice > p.price;

  // If every photo of a product fails to load, hide the card rather than
  // showing a broken-image icon.
  if (photoFailed) return null;

  return (
    <Link to={`/product/${p.id}`} className="group flex h-full w-full flex-col">
      <div className="relative overflow-hidden rounded-lg bg-muted">
        <LazyImage
          srcs={[p.image, ...(p.images || [])]}
          alt={p.title}
          ratio="aspect-square"
          width={400}
          sizes="(max-width: 640px) 34vw, (max-width: 1024px) 25vw, 200px"
          priority={priority}
          onAllFailed={() => setPhotoFailed(true)}
        />
      </div>

      {/* Body sized by its text: no fixed heights, nothing left empty */}
      <div className="flex flex-1 flex-col gap-1 pb-2 pt-1.5">
        <h3 className="line-clamp-2 overflow-hidden text-[13px] font-semibold leading-snug text-foreground sm:text-[14px]">
          Genuine {p.title}
        </h3>

        {(p.partNumber || p.position) && (
          <div className="flex flex-wrap items-center gap-1">
            {p.partNumber && (
              <span className="rounded bg-accent/15 px-1.5 py-0.5 font-mono text-[10px] font-bold text-accent">
                {p.partNumber}
              </span>
            )}
            {p.position && (
              <span className="rounded border border-border px-1.5 py-0.5 text-[10px] font-semibold text-muted-foreground">
                {p.position}
              </span>
            )}
          </div>
        )}

        {p.fitment && (
          <div className="truncate text-[11px] text-muted-foreground">Fits {p.fitment}</div>
        )}

        {p.shippingNote && (
          <div className="truncate text-[10px] text-muted-foreground">Ships in 2-4 weeks</div>
        )}

        <div className="mt-auto flex flex-wrap items-baseline gap-x-1.5 gap-y-0">
          <span className="whitespace-nowrap text-[15px] font-bold leading-tight text-foreground sm:text-[16px]">
            KES {p.price.toLocaleString()}
          </span>
          {hasWas && (
            <span className="whitespace-nowrap text-[12px] leading-tight text-muted-foreground line-through">
              {p.oldPrice!.toLocaleString()}
            </span>
          )}
        </div>
      </div>
    </Link>
  );
};
