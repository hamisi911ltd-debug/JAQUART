import { Search, ThumbsUp } from "lucide-react";
import { useState, useEffect, useCallback, useMemo, type FormEvent } from "react";
import { useNavigate } from "react-router-dom";
import { TopBar } from "@/components/TopBar";
import { BottomNav } from "@/components/BottomNav";
import { SiteFooter } from "@/components/SiteFooter";
import { ProductCard } from "@/components/ProductCard";
import { useSEO, SITE_URL } from "@/hooks/useSEO";
import { Pagination } from "@/components/Pagination";
import { getProductsPage, getProductsSync, transformDatabaseProduct, vehicleModels, categories, type ProductWithCategory } from "@/data/products";

declare global {
  interface Window { __early?: { mixed?: Promise<any>; trending?: Promise<any> } }
}

// The homepage is curated to one model for now: a part fits if its fitment
// text names Discovery 4 specifically, or is "All models".
const fitsDiscovery4 = (p: ProductWithCategory) => {
  const f = (p.fitment || "").toLowerCase();
  return f.includes("discovery 4") || f.includes("all models");
};

// Requested service checklist (routine consumables), in the order they
// should lead the homepage. Front/rear counterparts of the same part are
// listed as consecutive entries so they land next to each other in the grid
// with nothing in between, once sorted by forefrontRank() below.
const FOREFRONT_ORDER: ((p: ProductWithCategory) => boolean)[] = [
  (p) => /\bair (filter|cleaner)\b/i.test(p.title) && !/cabin|pollen/i.test(p.title),
  (p) => /\bpollen\b/i.test(p.title) || /cabin (air )?filter/i.test(p.title),
  (p) => /diesel filter/i.test(p.title) || /fuel filter/i.test(p.title),
  (p) => /brake pad/i.test(p.title) && /front/i.test(`${p.title} ${p.position ?? ""}`),
  (p) => /brake pad/i.test(p.title) && /rear/i.test(`${p.title} ${p.position ?? ""}`),
  (p) => /wear (sensor|warning wire|wire)/i.test(p.title) && /front/i.test(`${p.title} ${p.position ?? ""}`),
  (p) => /wear (sensor|warning wire|wire)/i.test(p.title) && /rear/i.test(`${p.title} ${p.position ?? ""}`),
  (p) => /brake disc/i.test(p.title) && /front/i.test(`${p.title} ${p.position ?? ""}`),
  (p) => /brake disc/i.test(p.title) && /rear/i.test(`${p.title} ${p.position ?? ""}`),
];

const forefrontRank = (p: ProductWithCategory) => {
  const i = FOREFRONT_ORDER.findIndex((test) => test(p));
  return i === -1 ? FOREFRONT_ORDER.length : i;
};

const Index = () => {
  const navigate = useNavigate();
  const [searchQ, setSearchQ] = useState("");
  const [searchVehicle, setSearchVehicle] = useState("");
  const [searchCategory, setSearchCategory] = useState("");

  const submitSearch = (e: FormEvent) => {
    e.preventDefault();
    const params = new URLSearchParams();
    if (searchQ.trim()) params.set("q", searchQ.trim());
    if (searchVehicle) params.set("fitment", searchVehicle);
    if (searchCategory) params.set("category", searchCategory);
    navigate(params.toString() ? `/search?${params.toString()}` : "/search");
  };

  const [products, setProducts] = useState<ProductWithCategory[]>(getProductsSync() || []);
  const [productsHasMore, setProductsHasMore] = useState(false);
  const [productsPage, setProductsPage] = useState(1);

  // ONE category-grouped request feeds the first page of "More to love". The
  // URL is also <link rel="preload">ed in index.html so it starts
  // downloading before this code has even loaded - keep them identical.
  const [homeMixed, setHomeMixed] = useState<ProductWithCategory[]>([]);

  const loadHome = useCallback(async () => {
    try {
      // use the request index.html already started (once), else ask now
      const early = window.__early?.mixed;
      if (window.__early) window.__early.mixed = undefined;
      let data = early ? await early : null;
      if (!data) {
        const res = await fetch('/api/products?sort=grouped&limit=200');
        data = res.ok ? await res.json() : null;
      }
      if (data) setHomeMixed(Array.isArray(data) ? data.map(transformDatabaseProduct) : []);
    } catch (e) {
      console.error('Error fetching products:', e);
    }
  }, []);

  useEffect(() => { loadHome(); }, [loadHome]);

  // "More to love" feed — the whole catalogue is featured on page 1 (every
  // product the single shared request above returned, not just a first
  // slice), so the homepage never looks sparse. Pagination only kicks in
  // once the catalogue outgrows that one request's limit. Refreshed on
  // focus/visibility so a page left open in a background tab still reflects
  // newly added products.
  useEffect(() => {
    if (productsPage !== 1) return;
    if (homeMixed.length === 0) return;
    setProducts(homeMixed.filter(fitsDiscovery4));
    setProductsHasMore(false);
  }, [productsPage, homeMixed]);

  useEffect(() => {
    const refreshProductList = async () => {
      if (productsPage === 1) {
        await loadHome();
        return;
      }
      const result = await getProductsPage({ sort: "grouped" }, productsPage);
      setProducts(result.items.filter(fitsDiscovery4));
      setProductsHasMore(result.hasMore);
    };
    if (productsPage !== 1) refreshProductList();

    const handleVisibilityChange = () => { if (!document.hidden) refreshProductList(); };
    window.addEventListener('storage', refreshProductList);
    window.addEventListener('focus', refreshProductList);
    document.addEventListener('visibilitychange', handleVisibilityChange);
    return () => {
      window.removeEventListener('storage', refreshProductList);
      window.removeEventListener('focus', refreshProductList);
      document.removeEventListener('visibilitychange', handleVisibilityChange);
    };
  }, [productsPage, loadHome]);

  // Fast-wearing / routinely replaced parts (filters, pads, etc.) lead the
  // homepage; everything else follows in one grid. With the catalogue now
  // curated to a single model, splitting the rest into one horizontal-scroll
  // row per category left most rows with only one or two items - a wide
  // mostly-empty strip on desktop. A single wrapping grid always fills each
  // line edge to edge regardless of how few items a category has.
  const wearItems = useMemo(
    () => products.filter((p) => p.isWearItem).sort((a, b) => forefrontRank(a) - forefrontRank(b)),
    [products],
  );
  const otherItems = useMemo(() => products.filter((p) => !p.isWearItem), [products]);

  useSEO({
    title: "",
    path: "/",
    // Lists the real products currently showing in "More To Love" as
    // Product entities — the more pages Google can see are full of
    // genuine, distinct products with real prices/images, the more of them
    // it has a reason to index and surface individually in search results.
    structuredData: products.length > 0 ? [{
      "@context": "https://schema.org",
      "@type": "ItemList",
      itemListElement: products.map((p, i) => ({
        "@type": "ListItem",
        position: i + 1,
        item: {
          "@type": "Product",
          name: p.title,
          image: p.image ? (p.image.startsWith("http") ? p.image : `${SITE_URL}${p.image}`) : undefined,
          url: `${SITE_URL}/product/${p.id}`,
          offers: {
            "@type": "Offer",
            price: p.price,
            priceCurrency: "KES",
            availability: "https://schema.org/InStock",
            url: `${SITE_URL}/product/${p.id}`,
          },
        },
      })),
    }] : undefined,
  });

  return (
    <div className="min-h-screen bg-background pb-24">
      <div className="sticky top-0 z-30">
        <TopBar />
      </div>

      <main className="mx-auto max-w-7xl px-4">
        {/* Real <h1> for the homepage — visually hidden (the header logo/tagline
            already carries this visually) but every page should have exactly
            one, and the homepage previously had none at all. */}
        <h1 className="sr-only">Jaquart Auto Parts Limited — Genuine Land Rover & Jaguar Spare Parts, Shop Online</h1>

        {/* Advanced search: name/part number plus vehicle & category dropdowns */}
        <section className="pt-3 pb-5">
          <form
            onSubmit={submitSearch}
            className="grid gap-2 rounded-2xl border border-border bg-card p-3 shadow-card sm:grid-cols-[1fr_auto_auto_auto] sm:items-center"
          >
            <div className="flex items-center rounded-full border border-border bg-background px-3">
              <Search className="h-4 w-4 shrink-0 text-accent" />
              <input
                value={searchQ}
                onChange={(e) => setSearchQ(e.target.value)}
                placeholder="Search by part name or part number…"
                className="w-full bg-transparent py-2.5 pl-2 text-sm outline-none placeholder:text-muted-foreground/70"
              />
            </div>
            <select
              value={searchVehicle}
              onChange={(e) => setSearchVehicle(e.target.value)}
              className="rounded-full border border-border bg-background px-3 py-2.5 text-sm text-foreground outline-none"
            >
              <option value="">All vehicles</option>
              {vehicleModels.map((m) => (
                <option key={m} value={m}>{m}</option>
              ))}
            </select>
            <select
              value={searchCategory}
              onChange={(e) => setSearchCategory(e.target.value)}
              className="rounded-full border border-border bg-background px-3 py-2.5 text-sm text-foreground outline-none"
            >
              <option value="">All categories</option>
              {categories.map((c) => (
                <option key={c.slug} value={c.slug}>{c.name}</option>
              ))}
            </select>
            <button
              type="submit"
              className="rounded-full gradient-accent px-5 py-2.5 text-sm font-bold text-accent-foreground shadow-accent hover:scale-105 transition-transform"
            >
              Search
            </button>
          </form>
        </section>

        {/* More to love feed */}
        <section className="pb-6">
          <div className="mb-3 flex items-center justify-center gap-2">
            <span className="h-px w-8 bg-border" />
            <ThumbsUp className="h-4 w-4 text-accent" />
            <h2 className="text-base font-extrabold text-foreground">More To Love</h2>
            <span className="h-px w-8 bg-border" />
          </div>
          {products.length === 0 ? (
            <p className="py-10 text-center text-sm text-muted-foreground">Loading products…</p>
          ) : (
            <>
              <div className="space-y-5">
                {wearItems.length > 0 && (
                  <div>
                    <h3 className="mb-2 px-0.5 text-sm font-bold text-foreground">Frequently Replaced Parts</h3>
                    <div className="grid grid-cols-2 gap-3 sm:grid-cols-3 md:grid-cols-4 lg:grid-cols-5">
                      {wearItems.map((p, i) => (
                        <ProductCard key={p.id} p={p} priority={i < 3} />
                      ))}
                    </div>
                  </div>
                )}
                {otherItems.length > 0 && (
                  <div>
                    <h3 className="mb-2 px-0.5 text-sm font-bold text-foreground">More Parts</h3>
                    <div className="grid grid-cols-2 gap-3 sm:grid-cols-3 md:grid-cols-4 lg:grid-cols-5">
                      {otherItems.map((p) => (
                        <ProductCard key={p.id} p={p} />
                      ))}
                    </div>
                  </div>
                )}
              </div>
              <Pagination page={productsPage} hasMore={productsHasMore} onChange={setProductsPage} />
            </>
          )}
        </section>
      </main>

      <SiteFooter />
      <BottomNav />
    </div>
  );
};

export default Index;
