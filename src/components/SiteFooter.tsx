import { Link } from "react-router-dom";
import { MessageCircle, ShieldCheck, Truck, Wallet } from "lucide-react";
import { vehicleModels, categories } from "@/data/products";
import { Logo } from "@/components/Logo";

export const CONTACT_PHONE_DISPLAY = "0143 531 813";
export const CONTACT_WHATSAPP = "254143531813";

const helpLinks = [
  { to: "/about", label: "About us" },
  { to: "/guides", label: "Shopping guides" },
  { to: "/contact", label: "Contact us" },
  { to: "/shipping-returns", label: "Delivery & returns" },
  { to: "/privacy", label: "Privacy policy" },
  { to: "/terms", label: "Terms of service" },
  { to: "/cookies", label: "Cookie policy" },
];

/** Site-wide footer: a dark, full-bleed band built around the Land Rover
 *  model range and part categories, rather than a generic link grid. */
export const SiteFooter = () => (
  <footer className="mt-8 bg-primary text-primary-foreground">
    <div className="mx-auto max-w-7xl px-4 pb-4 pt-6">
      <div className="flex flex-col gap-5 border-b border-white/10 pb-5 md:flex-row md:items-start md:justify-between">
        <div className="max-w-sm">
          <div className="w-fit scale-90 origin-left rounded-xl bg-white/95 px-2.5 py-1.5">
            <Logo />
          </div>
          <p className="mt-2.5 text-sm leading-snug text-primary-foreground/70">
            Genuine and quality aftermarket spare parts for the full Land Rover and Jaguar range. We stock parts by
            model, position and part number, deliver within Nairobi CBD and Mombasa CBD, and take secure M-Pesa
            payment on every order.
          </p>
          <a
            href={`https://wa.me/${CONTACT_WHATSAPP}`}
            className="mt-2.5 inline-flex items-center gap-2 rounded-full bg-landrover-green px-4 py-1.5 text-sm font-bold text-landrover-green-foreground shadow-md hover:brightness-110"
          >
            <MessageCircle className="h-4 w-4" /> Chat on WhatsApp
          </a>
        </div>

        <div className="grid flex-1 grid-cols-2 gap-6 sm:grid-cols-3">
          <div>
            <p className="text-xs font-bold uppercase tracking-wider text-accent">Shop by model</p>
            <ul className="mt-2 space-y-1 text-sm text-primary-foreground/80">
              {vehicleModels.slice(0, 6).map((m) => (
                <li key={m}>
                  <Link to={`/search?fitment=${encodeURIComponent(m)}`} className="hover:text-white hover:underline">
                    {m}
                  </Link>
                </li>
              ))}
            </ul>
          </div>

          <div>
            <p className="text-xs font-bold uppercase tracking-wider text-accent">Part categories</p>
            <ul className="mt-2 space-y-1 text-sm text-primary-foreground/80">
              {categories.slice(0, 6).map((c) => (
                <li key={c.slug}>
                  <Link to={`/category/${c.slug}`} className="hover:text-white hover:underline">
                    {c.name}
                  </Link>
                </li>
              ))}
            </ul>
          </div>

          <div className="col-span-2 sm:col-span-1">
            <p className="text-xs font-bold uppercase tracking-wider text-accent">Help &amp; information</p>
            <ul className="mt-2 grid grid-cols-2 gap-x-4 gap-y-1 text-sm text-primary-foreground/80 sm:grid-cols-1">
              {helpLinks.map((l) => (
                <li key={l.to}>
                  <Link to={l.to} className="hover:text-white hover:underline">{l.label}</Link>
                </li>
              ))}
            </ul>
          </div>
        </div>
      </div>

      <div className="flex flex-col gap-3 pt-4 text-xs text-primary-foreground/60 sm:flex-row sm:items-center sm:justify-between">
        <p>&copy; {new Date().getFullYear()} Jaquart Auto Parts Limited. All rights reserved.</p>
        <div className="flex flex-wrap items-center gap-x-5 gap-y-1.5">
          <span className="flex items-center gap-1.5"><ShieldCheck className="h-3.5 w-3.5 text-landrover-green" /> Quality checked parts</span>
          <span className="flex items-center gap-1.5"><Truck className="h-3.5 w-3.5 text-landrover-green" /> Nairobi &amp; Mombasa delivery</span>
          <span className="flex items-center gap-1.5"><Wallet className="h-3.5 w-3.5 text-landrover-green" /> Secure M-Pesa payment</span>
        </div>
      </div>
    </div>
  </footer>
);
