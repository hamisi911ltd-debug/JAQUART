import { Zap, ChevronRight, ThumbsUp } from "lucide-react";
import { Link } from "react-router-dom";
import { useState, useEffect, useMemo, useCallback } from "react";
import { TopBar } from "@/components/TopBar";
import { BottomNav } from "@/components/BottomNav";
import { SiteFooter } from "@/components/SiteFooter";
import { ProductCard } from "@/components/ProductCard";
import { FlashCountdown } from "@/components/FlashCountdown";
import { useSEO, SITE_URL } from "@/hooks/useSEO";
import { Pagination } from "@/components/Pagination";
import { categories, vehicleModels, getProductsPage, getProductsSync, getCategoryImages, transformDatabaseProduct, DEFAULT_PAGE_SIZE, type ProductWithCategory } from "@/data/products";

// e.g. "Range Rover Sport" -> "range-rover-sport", "F-PACE" -> "f-pace"
const modelSlug = (m: string) => m.toLowerCase().replace(/\s+/g, "-");

declare global {
  interface Window { __early?: { mixed?: Promise<any>; trending?: Promise<any> } }
}

const Index = () => {
  const [products, setProducts] = useState<ProductWithCategory[]>(getProductsSync() || []);
  const [productsHasMore, setProductsHasMore] = useState(false);
  const [productsPage, setProductsPage] = useState(1);
  const [flashDeals, setFlashDeals] = useState<ProductWithCategory[]>([]);
  const [catImages, setCatImages] = useState<Record<string, string>>({});

  useEffect(() => { getCategoryImages().then(setCatImages).catch(() => {}); }, []);
  // ONE category-mixed request feeds the Hot Deals cards, the first page of
  // "More to love" and the per-category photos (these used to be three
  // separate requests). The URL is also <link rel="preload">ed in index.html so
  // it starts downloading before this code has even loaded - keep them identical.
  const [homeMixed, setHomeMixed] = useState<ProductWithCategory[]>([]);

  const loadHome = useCallback(async () => {
    try {
      // use the request index.html already started (once), else ask now
      const early = window.__early?.mixed;
      if (window.__early) window.__early.mixed = undefined;
      let data = early ? await early : null;
      if (!data) {
        const res = await fetch('/api/products?sort=mixed&limit=100');
        data = res.ok ? await res.json() : null;
      }
      if (data) setHomeMixed(Array.isArray(data) ? data.map(transformDatabaseProduct) : []);
    } catch (e) {
      console.error('Error fetching products:', e);
    }
  }, []);

  useEffect(() => { loadHome(); }, [loadHome]);

  // Hot Deals cards — a category-mixed pool; each card flips to a new product.

  // Flash deals = trending products, fetched broadly enough to spread
  // across several categories so they can be shown as one batch per
  // category below rather than a single flat row.
  useEffect(() => {
    const fetchFlash = async () => {
      try {
        const early = window.__early?.trending;
        if (window.__early) window.__early.trending = undefined;
        let data = early ? await early : null;
        if (!data) {
          const res = await fetch('/api/products?sort=trending&limit=200');
          data = res.ok ? await res.json() : null;
        }
        if (data) setFlashDeals(Array.isArray(data) ? data.map(transformDatabaseProduct) : []);
      } catch (e) {
        console.error('Error fetching flash deals:', e);
      }
    };
    fetchFlash();
  }, []);

  // Flash deals grouped by category, in the site's category order, each
  // becoming its own independently side-scrollable batch.
  const flashByCategory = useMemo(() => {
    const map: Record<string, ProductWithCategory[]> = {};
    for (const p of flashDeals) {
      (map[p.category] ||= []).push(p);
    }
    return categories
      .map((c) => ({ category: c, items: (map[c.slug] || []).slice(0, 16) }))
      .filter((group) => group.items.length > 0);
  }, [flashDeals]);

  // "More to love" feed — one page at a time (see Pagination below). Page 1
  // comes straight from the shared request above; later pages are fetched when
  // asked for. Refreshed on focus/visibility so a page left open in a
  // background tab still reflects newly added products.
  useEffect(() => {
    if (productsPage !== 1) return;
    if (homeMixed.length === 0) return;
    setProducts(homeMixed.slice(0, DEFAULT_PAGE_SIZE));
    setProductsHasMore(homeMixed.length > DEFAULT_PAGE_SIZE);
  }, [productsPage, homeMixed]);

  useEffect(() => {
    const refreshProductList = async () => {
      if (productsPage === 1) {
        await loadHome();
        return;
      }
      const result = await getProductsPage({ sort: "mixed" }, productsPage);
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
            dealer sites it's benchmarked against offer. */}
        <section className="py-1 pb-3">
          <h2 className="mb-3 text-base font-extrabold text-foreground">Shop by Model</h2>
          <div className="-mx-4 overflow-x-auto scrollbar-hide px-4">
            <div className="flex gap-4">
              {vehicleModels.map((m) => (
                <Link
                  key={m}
                  to={`/search?fitment=${encodeURIComponent(m)}`}
                  className="group shrink-0 w-[220px] overflow-hidden rounded-2xl border border-border bg-card shadow-card transition hover:border-accent sm:w-[250px]"
                >
                  <div className="h-[140px] w-full overflow-hidden bg-white sm:h-[160px]">
                    <img
                      src={`/images/vehicles/${modelSlug(m)}.jpg`}
                      alt={m}
                      loading="lazy"
                      className="h-full w-full object-cover transition group-hover:scale-105"
                      onError={(e) => { e.currentTarget.style.display = "none"; }}
                    />
                  </div>
                  <div className="px-3 py-2.5 text-center text-base font-bold text-foreground group-hover:text-accent">
                    {m}
                  </div>
                </Link>
              ))}
            </div>
          </div>
        </section>

        {/* Shop by category — same image-card treatment as Shop by Model,
            using a real in-stock product photo per category when one exists. */}
        <section className="py-1 pb-3">
          <h2 className="mb-3 text-base font-extrabold text-foreground">Shop by Category</h2>
          <div className="-mx-4 overflow-x-auto scrollbar-hide px-4">
            <div className="flex gap-4">
              {categories.map((c) => (
                <Link
                  key={c.slug}
                  to={`/category/${c.slug}`}
                  className="group shrink-0 w-[180px] overflow-hidden rounded-2xl border border-border bg-card shadow-card transition hover:border-accent"
                >
                  <div className="h-[120px] w-full overflow-hidden bg-muted">
                    <img
                      src={catImages[c.slug] || c.img}
                      alt={c.name}
                      loading="lazy"
                      className="h-full w-full scale-150 object-cover transition group-hover:scale-[1.6]"
                    />
                  </div>
                  <div className="px-3 py-1.5 text-center text-sm font-bold leading-tight text-foreground group-hover:text-accent">
                    {c.name}
                  </div>
                </Link>
              ))}
            </div>
          </div>
        </section>

        {/* Flash deals — one horizontally-scrollable batch per category */}
        {flashByCategory.length > 0 && (
          <section className="mb-4 rounded-xl bg-card p-3 shadow-card">
            <div className="mb-3 flex items-center justify-between gap-2">
              <div className="flex min-w-0 items-center gap-2">
                <div className="flex shrink-0 items-center gap-1 rounded-md bg-destructive px-2 py-1">
                  <Zap className="h-3.5 w-3.5 fill-destructive-foreground text-destructive-foreground" />
                  <span className="whitespace-nowrap text-xs font-extrabold text-destructive-foreground">Flash Deals</span>
                </div>
                <FlashCountdown />
              </div>
              <Link to="/search?sort=trending" className="flex shrink-0 items-center text-xs font-bold text-accent">
                More <ChevronRight className="h-3.5 w-3.5" />
              </Link>
            </div>

            <div className="space-y-4">
              {flashByCategory.map(({ category, items }) => (
                <div key={category.slug}>
                  <div className="mb-1.5 flex items-center justify-between">
                    <h3 className="text-sm font-bold text-foreground">{category.name}</h3>
                    <Link to={`/category/${category.slug}`} className="text-xs font-semibold text-accent">
                      See all
                    </Link>
                  </div>
                  {/* Phones: a side-scrolling strip. From tablet width up: ONE row that spreads
                      across the full width - as many cards as fit, no empty space at the end. */}
                  <div className="-mx-1 overflow-x-auto scrollbar-hide px-1 md:mx-0 md:overflow-hidden md:px-0">
                    <div className="flex gap-3 md:grid md:grid-rows-1 md:auto-rows-[0] md:gap-x-4 md:gap-y-0 md:overflow-hidden md:[grid-template-columns:repeat(auto-fill,minmax(200px,1fr))]">
                      {items.map((p) => (
                        <div key={p.id} className="w-[190px] shrink-0 md:w-auto">
                          <ProductCard p={p} />
                        </div>
                      ))}
                    </div>
                  </div>
                </div>
              ))}
            </div>
          </section>
        )}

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
              <div className="grid grid-cols-2 gap-3 sm:grid-cols-3 md:grid-cols-4 md:gap-4 lg:grid-cols-5 xl:grid-cols-6">
                {products.map((p, i) => (
                  <ProductCard key={p.id} p={p} priority={i < 6} />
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
