import { useParams, Link } from "react-router-dom";
import { useEffect, useState } from "react";
import { PageShell } from "@/components/PageShell";
import { useSEO, SITE_URL } from "@/hooks/useSEO";
import { categories, vehicleModels, getProducts, type ProductWithCategory } from "@/data/products";

// e.g. "Range Rover Sport" -> "range-rover-sport", "F-PACE" -> "f-pace"
const modelSlug = (m: string) => m.toLowerCase().replace(/\s+/g, "-");

// This vehicle's own page: a subcategory picker (Engine, Cooling System,
// Brakes...) rather than a long scroll of every part at once. Tapping a
// subcategory goes to /search?fitment=X&category=Y — the existing listing
// page, just with both filters applied instead of one.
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

  // How many of this model's parts fall in each category, in the site's
  // canonical category order — only categories with at least one match
  // are shown, so a Jaguar model with just 2 stocked categories doesn't
  // show 8 empty tiles.
  const counts: Record<string, number> = {};
  for (const p of items) counts[p.category] = (counts[p.category] || 0) + 1;
  const subcats = categories.filter((c) => counts[c.slug] > 0);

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

      <h2 className="mb-3 text-base font-extrabold text-foreground">Shop by Category</h2>
      {loading ? (
        <p className="rounded-xl bg-card p-8 text-center text-sm text-muted-foreground shadow-card">
          Loading categories…
        </p>
      ) : subcats.length === 0 ? (
        <p className="rounded-xl bg-card p-8 text-center text-sm text-muted-foreground shadow-card">
          No parts listed for this model yet. Check back soon!
        </p>
      ) : (
        <div className="grid grid-cols-2 gap-3 sm:grid-cols-3 md:grid-cols-4 lg:grid-cols-5">
          {subcats.map((c) => (
            <Link
              key={c.slug}
              to={`/search?fitment=${encodeURIComponent(model)}&category=${c.slug}`}
              className="group overflow-hidden rounded-2xl border border-border bg-card shadow-card transition hover:border-accent"
            >
              <div className="h-[100px] w-full overflow-hidden bg-muted sm:h-[120px]">
                <img
                  src={c.img}
                  alt={c.name}
                  loading="lazy"
                  className="h-full w-full object-cover transition group-hover:scale-105"
                />
              </div>
              <div className="flex items-center justify-between gap-1 px-3 py-2">
                <span className="text-sm font-bold leading-tight text-foreground group-hover:text-accent">
                  {c.name}
                </span>
                <span className="shrink-0 text-xs font-semibold text-muted-foreground">{counts[c.slug]}</span>
              </div>
            </Link>
          ))}
        </div>
      )}
    </PageShell>
  );
};

export default VehiclePage;
