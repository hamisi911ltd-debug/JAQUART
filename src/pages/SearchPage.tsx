import { useSearchParams } from "react-router-dom";
import { PageShell } from "@/components/PageShell";
import { ProductCard } from "@/components/ProductCard";
import { Pagination } from "@/components/Pagination";
import { useState, useEffect } from "react";
import { getProductsPage, vehicleModels, categories, type ProductWithCategory, type GetProductsParams } from "@/data/products";

const categoryName = (slug: string) => categories.find((c) => c.slug === slug)?.name ?? slug;

const SearchPage = () => {
  const [params, setParams] = useSearchParams();
  const initial = params.get("q") ?? "";
  const fitment = params.get("fitment") ?? undefined;
  const category = params.get("category") ?? undefined;
  // Browsing a specific vehicle's whole catalogue (no category picked yet):
  // default to grouping by system (engine, suspension, brakes...) instead
  // of "just listed". Once a category is also picked (from the vehicle's
  // own page), the results are already one category, so grouping would
  // just repeat one heading — skip it. An explicit ?sort= still overrides.
  const sort = (params.get("sort") ?? (fitment && !category ? "grouped" : undefined)) as GetProductsParams["sort"] | undefined;
  const [q, setQ] = useState(initial);
  const [results, setResults] = useState<ProductWithCategory[]>([]);
  const [hasMore, setHasMore] = useState(false);
  const [loading, setLoading] = useState(true);
  const [page, setPage] = useState(1);
  const term = (params.get("q") ?? "").toLowerCase();

  // A new search term, model/category filter or sort starts back at page 1.
  useEffect(() => {
    setPage(1);
  }, [term, sort, fitment, category]);

  useEffect(() => {
    const fetchProducts = async () => {
      setLoading(true);
      const result = await getProductsPage({ search: term || undefined, sort, fitment, category }, page);
      setResults(result.items);
      setHasMore(result.hasMore);
      setLoading(false);
    };
    fetchProducts();
  }, [term, sort, fitment, category, page]);

  const getTitle = () => {
    if (fitment && category) return `${fitment} — ${categoryName(category)}`;
    if (fitment) return `${fitment} parts`;
    if (term) return `Results for "${term}"`;
    if (sort === 'trending') return 'Trending Products';
    if (sort === 'newest') return 'Just Listed';
    return 'Browse All Products';
  };

  const toggleModel = (model: string) => {
    const next = new URLSearchParams(params);
    if (fitment === model) next.delete("fitment");
    else next.set("fitment", model);
    setParams(next);
  };

  return (
    <PageShell title={getTitle()} noIndex>
      <form
        onSubmit={(e) => { e.preventDefault(); setParams(q ? { q } : {}); }}
        className="mb-4 flex gap-2"
      >
        <input
          value={q}
          onChange={(e) => setQ(e.target.value)}
          placeholder="Search by part name or part number..."
          className="flex-1 rounded-full border border-border bg-background px-4 py-2.5 text-sm outline-none focus:ring-2 focus:ring-primary/40"
        />
        <button className="rounded-full gradient-accent px-5 py-2.5 text-sm font-bold text-accent-foreground shadow-accent">Search</button>
      </form>
      <div className="mb-4 -mx-4 overflow-x-auto scrollbar-hide px-4">
        <div className="flex gap-2">
          {vehicleModels.map((m) => (
            <button
              key={m}
              onClick={() => toggleModel(m)}
              className={`shrink-0 whitespace-nowrap rounded-full border px-3.5 py-1.5 text-xs font-bold transition ${
                fitment === m
                  ? "border-accent bg-accent text-accent-foreground"
                  : "border-border bg-card text-foreground"
              }`}
            >
              {m}
            </button>
          ))}
        </div>
      </div>
      {loading ? (
        <p className="rounded-xl bg-card p-8 text-center text-sm text-muted-foreground shadow-card">Loading products...</p>
      ) : results.length === 0 ? (
        <p className="rounded-xl bg-card p-8 text-center text-sm text-muted-foreground shadow-card">No matches. Try a different keyword.</p>
      ) : (
        <>
          {sort === "grouped" ? (
            // One heading + grid per system (engine, suspension, brakes...)
            // so a vehicle's whole catalogue reads one group at a time
            // instead of mixed together. Results already arrive ordered by
            // category from the API, so a simple linear scan groups them.
            (() => {
              const groups: { category: string; items: ProductWithCategory[] }[] = [];
              for (const p of results) {
                const g = groups[groups.length - 1];
                if (g && g.category === p.category) g.items.push(p);
                else groups.push({ category: p.category, items: [p] });
              }
              return groups.map((g) => (
                <div key={g.category} className="mb-5">
                  <h2 className="mb-2 text-sm font-extrabold uppercase tracking-wide text-accent">
                    {categoryName(g.category)}
                  </h2>
                  <div className="grid grid-cols-2 gap-3 sm:grid-cols-3 md:grid-cols-4 md:gap-4 lg:grid-cols-5 xl:grid-cols-6">
                    {g.items.map((p) => <ProductCard key={p.id} p={p} />)}
                  </div>
                </div>
              ));
            })()
          ) : (
            <div className="grid grid-cols-2 gap-3 sm:grid-cols-3 md:grid-cols-4 md:gap-4 lg:grid-cols-5 xl:grid-cols-6">
              {results.map((p) => <ProductCard key={p.id} p={p} />)}
            </div>
          )}
          <Pagination page={page} hasMore={hasMore} onChange={setPage} loading={loading} />
        </>
      )}
    </PageShell>
  );
};

export default SearchPage;
