import { useSearchParams } from "react-router-dom";
import { PageShell } from "@/components/PageShell";
import { ProductCard } from "@/components/ProductCard";
import { Pagination } from "@/components/Pagination";
import { useState, useEffect } from "react";
import { getProductsPage, landRoverModels, type ProductWithCategory, type GetProductsParams } from "@/data/products";

const SearchPage = () => {
  const [params, setParams] = useSearchParams();
  const initial = params.get("q") ?? "";
  const sort = (params.get("sort") ?? undefined) as GetProductsParams["sort"] | undefined;
  const fitment = params.get("fitment") ?? undefined;
  const [q, setQ] = useState(initial);
  const [results, setResults] = useState<ProductWithCategory[]>([]);
  const [hasMore, setHasMore] = useState(false);
  const [loading, setLoading] = useState(true);
  const [page, setPage] = useState(1);
  const term = (params.get("q") ?? "").toLowerCase();

  // A new search term, model filter or sort starts back at page 1.
  useEffect(() => {
    setPage(1);
  }, [term, sort, fitment]);

  useEffect(() => {
    const fetchProducts = async () => {
      setLoading(true);
      const result = await getProductsPage({ search: term || undefined, sort, fitment }, page);
      setResults(result.items);
      setHasMore(result.hasMore);
      setLoading(false);
    };
    fetchProducts();
  }, [term, sort, fitment, page]);

  const getTitle = () => {
    if (fitment) return `Land Rover ${fitment} parts`;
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
          {landRoverModels.map((m) => (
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
          <div className="grid grid-cols-3 gap-1.5 sm:grid-cols-4 md:grid-cols-6 md:gap-2 lg:grid-cols-7 xl:grid-cols-8">
            {results.map((p) => <ProductCard key={p.id} p={p} />)}
          </div>
          <Pagination page={page} hasMore={hasMore} onChange={setPage} loading={loading} />
        </>
      )}
    </PageShell>
  );
};

export default SearchPage;
