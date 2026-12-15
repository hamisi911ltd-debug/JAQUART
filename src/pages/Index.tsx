import { ThumbsUp } from "lucide-react";
import { Link } from "react-router-dom";
import { useState, useEffect, useCallback, useMemo } from "react";
import { TopBar } from "@/components/TopBar";
import { BottomNav } from "@/components/BottomNav";
import { SiteFooter } from "@/components/SiteFooter";
import { ProductCard } from "@/components/ProductCard";
import { useSEO, SITE_URL } from "@/hooks/useSEO";
import { Pagination } from "@/components/Pagination";
import { categories, landRoverModels, jaguarModels, getProductsPage, getProductsSync, getCategoryImages, transformDatabaseProduct, type ProductWithCategory } from "@/data/products";

// e.g. "Range Rover Sport" -> "range-rover-sport", "F-PACE" -> "f-pace"
const modelSlug = (m: string) => m.toLowerCase().replace(/\s+/g, "-");

declare global {
  interface Window { __early?: { mixed?: Promise<any>; trending?: Promise<any> } }
}

const Index = () => {
  const [products, setProducts] = useState<ProductWithCategory[]>(getProductsSync() || []);
  const [productsHasMore, setProductsHasMore] = useState(false);
  const [productsPage, setProductsPage] = useState(1);
  const [catImages, setCatImages] = useState<Record<string, string>>({});

  useEffect(() => { getCategoryImages().then(setCatImages).catch(() => {}); }, []);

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
    setProducts(homeMixed);
    setProductsHasMore(false);
  }, [productsPage, homeMixed]);

  useEffect(() => {
    const refreshProductList = async () => {
      if (productsPage === 1) {
        await loadHome();
        return;
      }
      const result = await getProductsPage({ sort: "grouped" }, productsPage);
      setProducts(result.items);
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

  // Group this page's products by category, in the same order as the
  // category rail above, so "More to love" reads as one row per system
  // (engine, interior, ...) instead of unrelated parts side by side.
  const productRows = useMemo(() => {
    const byCategory = new Map<string, ProductWithCategory[]>();
    for (const p of products) {
      const list = byCategory.get(p.category);
      if (list) list.push(p); else byCategory.set(p.category, [p]);
    }
    return categories
      .map((c) => ({ slug: c.slug, name: c.name, items: byCategory.get(c.slug) || [] }))
      .filter((row) => row.items.length > 0);
  }, [products]);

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

        {/* Shop by model — the fitment filter every Land Rover spares buyer
            actually needs, which neither general-retail competitors nor the
            dealer sites it's benchmarked against offer. Land Rover leads,
            full-width and on its own, since it's the large majority of the
            catalogue; Jaguar gets its own smaller row below. */}
        <section className="py-1 pb-3">
          <h2 className="mb-3 text-base font-extrabold text-foreground">Shop Land Rover by Model</h2>
          <div className="-mx-4 overflow-x-auto scrollbar-hide px-4">
            <div className="flex gap-3">
              {landRoverModels.map((m) => (
                <Link
                  key={m}
                  to={`/vehicle/${modelSlug(m)}`}
                  className="group shrink-0 w-[140px] overflow-hidden rounded-2xl border border-border bg-card shadow-card transition hover:border-accent"
                >
                  <div className="h-[95px] w-full overflow-hidden bg-white">
                    <img
                      src={`/images/vehicles/${modelSlug(m)}.jpg`}
                      alt={m}
                      loading="lazy"
                      className="h-full w-full object-cover transition group-hover:scale-105"
                      onError={(e) => { e.currentTarget.style.display = "none"; }}
                    />
                  </div>
                  <div className="px-1.5 py-1 text-center text-xs font-bold leading-tight text-foreground group-hover:text-accent">
                    {m}
                  </div>
                </Link>
              ))}
            </div>
          </div>
        </section>

        {/* Jaguar — secondary row, smaller presence since Land Rover parts
            are the bulk of the catalogue. */}
        <section className="py-1 pb-3">
          <h2 className="mb-3 text-sm font-bold text-muted-foreground">Shop Jaguar by Model</h2>
          <div className="-mx-4 overflow-x-auto scrollbar-hide px-4">
            <div className="flex gap-2.5">
              {jaguarModels.map((m) => (
                <Link
                  key={m}
                  to={`/vehicle/${modelSlug(m)}`}
                  className="group shrink-0 w-[110px] overflow-hidden rounded-xl border border-border bg-card shadow-card transition hover:border-accent"
                >
                  <div className="h-[75px] w-full overflow-hidden bg-white">
                    <img
                      src={`/images/vehicles/${modelSlug(m)}.jpg`}
                      alt={m}
                      loading="lazy"
                      className="h-full w-full object-cover transition group-hover:scale-105"
                      onError={(e) => { e.currentTarget.style.display = "none"; }}
                    />
                  </div>
                  <div className="px-1 py-0.5 text-center text-[11px] font-bold leading-tight text-foreground group-hover:text-accent">
                    {m}
                  </div>
                </Link>
              ))}
            </div>
          </div>
        </section>

        {/* Shop by category — each vehicle's own page (/vehicle/:slug) is
            where its parts are now browsed by category; this row is the
            quick way in when you want a part type rather than a model. */}
        <section className="py-1 pb-3">
          <h2 className="mb-3 text-base font-extrabold text-foreground">Shop by Category</h2>
          <div className="-mx-4 overflow-x-auto scrollbar-hide px-4">
            <div className="flex gap-3">
              {categories.map((c) => (
                <Link
                  key={c.slug}
                  to={`/category/${c.slug}`}
                  className="group shrink-0 w-[140px] overflow-hidden rounded-2xl border border-border bg-card shadow-card transition hover:border-accent"
                >
                  <div className="h-[95px] w-full overflow-hidden bg-muted">
                    <img
                      src={catImages[c.slug] || c.img}
                      alt={c.name}
                      loading="lazy"
                      className="h-full w-full object-cover transition group-hover:scale-105"
                    />
                  </div>
                  <div className="px-1 py-0.5 text-center text-[11px] font-bold leading-[1.15] text-foreground group-hover:text-accent">
                    {c.name}
                  </div>
                </Link>
              ))}
            </div>
          </div>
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
                {productRows.map((row) => (
                  <div key={row.slug}>
                    <h3 className="mb-2 px-0.5 text-sm font-bold text-foreground">{row.name}</h3>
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
