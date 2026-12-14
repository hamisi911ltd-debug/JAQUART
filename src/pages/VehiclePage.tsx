import { useParams, Link } from "react-router-dom";
import { useEffect, useMemo, useState } from "react";
import { PageShell } from "@/components/PageShell";
import { ProductCard } from "@/components/ProductCard";
import { useSEO, SITE_URL } from "@/hooks/useSEO";
import { categories, vehicleModels, getProducts, type ProductWithCategory } from "@/data/products";

// e.g. "Range Rover Sport" -> "range-rover-sport", "F-PACE" -> "f-pace"
const modelSlug = (m: string) => m.toLowerCase().replace(/\s+/g, "-");

// This vehicle's own page: every one of its parts, shown straight away,
// grouped into one horizontally-scrollable row per category (same layout as
// the homepage's "More To Love" feed) — not a category picker that makes
// you tap through to a second page before seeing a single part.
const VehiclePage = () => {
  const { slug = "" } = useParams();
  const model = vehicleModels.find((m) => modelSlug(m) === slug);
  const [items, setItems] = useState<ProductWithCategory[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    if (!model) return;
    let cancelled = false;
    setLoading(true);
    getProducts({ fitment: model, sort: "grouped", limit: 200 }).then((data) => {
      if (!cancelled) {
        setItems(data);
        setLoading(false);
      }
    });
    return () => { cancelled = true; };
  }, [model]);

  // Every part, grouped by category in the site's canonical category order
  // (engine through wheels) — only categories with at least one match get a
  // row, so a Jaguar model with just 2 stocked categories doesn't show 8
  // empty ones.
  const productRows = useMemo(() => {
    const byCategory = new Map<string, ProductWithCategory[]>();
    for (const p of items) {
      const list = byCategory.get(p.category);
      if (list) list.push(p); else byCategory.set(p.category, [p]);
    }
    return categories
      .map((c) => ({ slug: c.slug, name: c.name, items: byCategory.get(c.slug) || [] }))
      .filter((row) => row.items.length > 0);
  }, [items]);

  useSEO({
    title: model ? `${model} parts` : "Vehicle",
    description: model
      ? `Shop genuine ${model} parts by category on Jaquart Auto Parts Limited — engine, suspension, brakes, filters and more.`
      : undefined,
    path: `/vehicle/${slug}`,
    structuredData: model ? [
      {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        itemListElement: [
          { "@type": "ListItem", position: 1, name: "Home", item: SITE_URL + "/" },
          { "@type": "ListItem", position: 2, name: model, item: `${SITE_URL}/vehicle/${slug}` },
        ],
      },
    ] : undefined,
  });

  if (!model) {
    return (
      <PageShell title="Vehicle" noIndex>
        <p className="rounded-xl bg-card p-8 text-center text-sm text-muted-foreground shadow-card">
          Unknown vehicle.
        </p>
      </PageShell>
    );
  }

  return (
    <PageShell title={model}>
      {/* Vehicle hero */}
      <div className="relative mb-4 h-32 overflow-hidden rounded-2xl shadow-card sm:h-44 md:h-56">
        <img
          src={`/images/vehicles/${slug}.jpg`}
          alt={model}
          className="absolute inset-0 h-full w-full object-cover object-center"
          onError={(e) => { e.currentTarget.style.display = "none"; }}
        />
        <div className="absolute inset-0 bg-gradient-to-r from-primary/95 via-primary/60 to-primary/10" />
        <div className="absolute inset-0 flex flex-col justify-center px-5 md:px-8">
          <span className="text-xl font-extrabold text-primary-foreground sm:text-2xl md:text-3xl">{model}</span>
          <span className="mt-1 text-xs font-medium text-primary-foreground/85 sm:text-sm md:text-base">
            {loading ? "Loading parts…" : `${items.length} part${items.length === 1 ? "" : "s"} in stock`}
          </span>
        </div>
      </div>

      {/* Vehicle switcher — jump to another model's page without going home */}
      <div className="mb-4 -mx-4 overflow-x-auto scrollbar-hide px-4">
        <div className="flex gap-2">
          {vehicleModels.map((m) => {
            const active = m === model;
            return (
              <Link
                key={m}
                to={`/vehicle/${modelSlug(m)}`}
                className={`shrink-0 whitespace-nowrap rounded-full border px-3.5 py-1.5 text-xs font-bold transition ${
                  active
                    ? "border-accent bg-accent text-accent-foreground"
                    : "border-border bg-card text-foreground hover:bg-secondary"
                }`}
              >
                {m}
              </Link>
            );
          })}
        </div>
      </div>

      {/* Category quick-jump — same categories as the rows below, just a
          fast way to scroll straight to one on a long page. */}
      {productRows.length > 1 && (
        <div className="mb-4 -mx-4 overflow-x-auto scrollbar-hide px-4">
          <div className="flex gap-2">
            {productRows.map((row) => (
              <a
                key={row.slug}
                href={`#${row.slug}`}
                className="shrink-0 whitespace-nowrap rounded-full border border-border bg-card px-3.5 py-1.5 text-xs font-bold text-foreground transition hover:bg-secondary"
              >
                {row.name}
              </a>
            ))}
          </div>
        </div>
      )}

      {loading ? (
        <p className="rounded-xl bg-card p-8 text-center text-sm text-muted-foreground shadow-card">
          Loading parts…
        </p>
      ) : productRows.length === 0 ? (
        <p className="rounded-xl bg-card p-8 text-center text-sm text-muted-foreground shadow-card">
          No parts listed for this model yet. Check back soon!
        </p>
      ) : (
        <div className="space-y-5">
          {productRows.map((row) => (
            <div key={row.slug} id={row.slug} className="scroll-mt-20">
              <div className="mb-2 flex items-center justify-between px-0.5">
                <h2 className="text-sm font-bold text-foreground">{row.name}</h2>
                <Link
                  to={`/search?fitment=${encodeURIComponent(model)}&category=${row.slug}`}
                  className="text-xs font-semibold text-accent hover:underline"
                >
                  See all {row.items.length} &rsaquo;
                </Link>
              </div>
              <div className="-mx-4 overflow-x-auto scrollbar-hide px-4">
                <div className="flex gap-3">
                  {row.items.map((p, i) => (
                    <div key={p.id} className="w-[160px] shrink-0 sm:w-[190px]">
                      <ProductCard p={p} priority={i < 3} />
                    </div>
                  ))}
                </div>
              </div>
            </div>
          ))}
        </div>
      )}
    </PageShell>
  );
};

export default VehiclePage;
