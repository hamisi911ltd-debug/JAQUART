import { Search, ShoppingCart } from "lucide-react";
import { Logo } from "./Logo";
import { Link, useNavigate } from "react-router-dom";
import { useState, type FormEvent } from "react";
import { useShop } from "@/store/shop";

export const TopBar = () => {
  const navigate = useNavigate();
  const { cartCount } = useShop();
  const [q, setQ] = useState("");

  const submit = (e: FormEvent) => {
    e.preventDefault();
    const term = q.trim();
    navigate(term ? `/search?q=${encodeURIComponent(term)}` : "/search");
  };

  return (
    <header className="sticky top-0 z-30 border-b border-border bg-card/95 backdrop-blur-lg">
      <div className="mx-auto flex max-w-7xl items-center gap-3 px-4 py-2">
        <Link to="/" aria-label="Jaquart home">
          <Logo />
        </Link>
        <form onSubmit={submit} className="relative ml-auto hidden flex-1 max-w-xl md:block">
          <div className="group rounded-full bg-gradient-to-r from-accent/50 via-primary/30 to-accent/50 p-[1.5px] shadow-sm transition-all focus-within:shadow-accent focus-within:from-accent focus-within:to-accent">
            <div className="flex items-center rounded-full bg-background">
              <Search className="ml-4 h-4 w-4 shrink-0 text-accent" />
              <input
                value={q}
                onChange={(e) => setQ(e.target.value)}
                placeholder="Search part name, part number, or model…"
                className="w-full bg-transparent py-2.5 pl-2.5 pr-24 text-sm outline-none placeholder:text-muted-foreground/70"
              />
            </div>
          </div>
          <button type="submit" className="absolute right-1 top-1/2 -translate-y-1/2 rounded-full gradient-accent px-4 py-1.5 text-xs font-bold text-accent-foreground shadow-accent hover:scale-105 transition-transform">
            Search
          </button>
        </form>

        <div className="ml-auto flex items-center gap-2 sm:ml-0">
          <Link
            to="/cart"
            className="relative flex h-9 w-9 items-center justify-center rounded-full bg-muted text-foreground hover:bg-secondary"
            aria-label="Cart"
          >
            <ShoppingCart className="h-4 w-4" />
            {cartCount > 0 && (
              <span className="absolute -top-1 -right-1 flex h-5 min-w-5 items-center justify-center rounded-full bg-red-500 px-1 text-[10px] font-bold text-white shadow-lg">
                {cartCount}
              </span>
            )}
          </Link>
        </div>
      </div>
      {/* Mobile search */}
      <form onSubmit={submit} className="px-4 pb-3 md:hidden">
        <div className="rounded-full bg-gradient-to-r from-accent/50 via-primary/30 to-accent/50 p-[1.5px] shadow-sm transition-all focus-within:shadow-accent focus-within:from-accent focus-within:to-accent">
          <div className="flex items-center rounded-full bg-background">
            <Search className="ml-4 h-4 w-4 shrink-0 text-accent" />
            <input
              value={q}
              onChange={(e) => setQ(e.target.value)}
              placeholder="Search part name or model…"
              className="w-full bg-transparent py-2.5 pl-2.5 pr-3 text-sm outline-none placeholder:text-muted-foreground/70"
            />
          </div>
        </div>
      </form>
    </header>
  );
};
