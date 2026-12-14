import type { Product } from "@/components/ProductCard";

// Category illustrations: brand-coloured icon tiles (navy + red, matching the
// Jaquart logo) drawn as SVGs — see getCategoryImages() below, which prefers
// an actual in-stock item's photo over these when one exists.
import catEngine from "@/assets/categories/engine.svg";
import catSuspension from "@/assets/categories/suspension.svg";
import catBrakes from "@/assets/categories/brakes.svg";
import catFilters from "@/assets/categories/filters.svg";
import catElectrical from "@/assets/categories/electrical.svg";
import catCooling from "@/assets/categories/cooling.svg";
import catTransmission from "@/assets/categories/transmission.svg";
import catBody from "@/assets/categories/body.svg";
import catInterior from "@/assets/categories/interior.svg";
import catWheels from "@/assets/categories/wheels.svg";
import { shortProductTitle } from "@/lib/productTitle";

// Every Land Rover model line we stock parts for. Used for the "Shop by
// model" fitment filter — a product's fitment field lists which of these it
// fits (or "All models").
export const landRoverModels = [
  "Defender",
  "Discovery 3",
  "Discovery 4",
  "Discovery 5",
  "Discovery Sport",
  "Range Rover",
  "Range Rover Sport",
  "Range Rover Evoque",
  "Range Rover Velar",
  "Freelander 1",
  "Freelander 2",
] as const;

// Jaguar model lines we stock parts for, alongside the Land Rover range
// above — Jaquart covers both marques under the one JLR-group umbrella.
export const jaguarModels = [
  "XE",
  "XF",
  "XJ",
  "F-PACE",
  "F-TYPE",
  "E-PACE",
] as const;

// Combined "Shop by model" list across both brands.
export const vehicleModels = [...landRoverModels, ...jaguarModels] as const;

export type ProductWithCategory = Product & {
  category: string;
  /** Vehicle model(s) this part fits, e.g. "Land Rover: Defender, Discovery" or "...: All models". */
  fitment?: string;
  /** Exactly where on the vehicle the part is fitted, e.g. "Front Left", "Rear Axle". */
  position?: string;
  /** True for a routine service/consumable item (filters, pads, bushings, fluids) with an expected wear interval. */
  isWearItem?: boolean;
  description?: string;
  images?: string[];
  seller?: {
    name: string;
    email: string;
    phone: string;
    campus: string;
  };
  reviews?: {
    id: string;
    userName: string;
    rating: number;
    comment: string;
    date: string;
    verified: boolean;
  }[];
  totalReviews?: number;
};

// Jaquart is a single-brand Land Rover spares shop, so every category below
// is a part category (not a general-retail department) and every product in
// the catalogue fits one or more Land Rover model.
export const categories = [
  { slug: "engine", name: "Engine Parts", img: catEngine },
  { slug: "suspension", name: "Suspension & Steering", img: catSuspension },
  { slug: "brakes", name: "Brakes", img: catBrakes },
  { slug: "filters", name: "Filters & Fluids", img: catFilters },
  { slug: "electrical", name: "Electrical & Lighting", img: catElectrical },
  { slug: "cooling", name: "Cooling System", img: catCooling },
  { slug: "transmission", name: "Transmission & Drivetrain", img: catTransmission },
  { slug: "body", name: "Body & Exterior", img: catBody },
  { slug: "interior", name: "Interior & Trim", img: catInterior },
  { slug: "wheels", name: "Wheels, Tyres & Accessories", img: catWheels },
];

// Function to transform database product to frontend format
export const transformDatabaseProduct = (dbProduct: any): ProductWithCategory => {
  // Parse images JSON string safely
  let images: string[] = [];
  try {
    if (typeof dbProduct.images === 'string') {
      images = JSON.parse(dbProduct.images);
    } else if (Array.isArray(dbProduct.images)) {
      images = dbProduct.images;
    }
  } catch (error) {
    console.error('Error parsing product images:', error);
    images = [];
  }

  // Use image_url as primary image, fallback to first image in array
  const primaryImage = dbProduct.image_url || images[0] || '/placeholder.svg';

  return {
    id: dbProduct.id,
    // Marketplace titles are keyword-stuffed; shoppers see just the important part.
    title: shortProductTitle(dbProduct.title),
    price: parseFloat(dbProduct.price),
    oldPrice: dbProduct.original_price ? parseFloat(dbProduct.original_price) : undefined,
    image: primaryImage,
    campus: dbProduct.location || 'Unknown',
    rating: parseFloat(dbProduct.rating) || 0,
    sold: dbProduct.reviews_count || 0,
    category: dbProduct.category,
    fitment: dbProduct.fitment || undefined,
    partNumber: dbProduct.part_number || undefined,
    position: dbProduct.position || undefined,
    isWearItem: !!dbProduct.is_wear_item,
    description: dbProduct.description,
    images,
    totalReviews: dbProduct.reviews_count || 0,
    shippingNote: dbProduct.shipping_note || undefined,
  };
};

export interface GetProductsParams {
  category?: string;
  /** Vehicle model to filter by, e.g. "Defender" or "F-PACE" — matches parts fitted to that model or marked "All models". */
  fitment?: string;
  sort?: "newest" | "trending" | "price_low" | "price_high" | "rating" | "mixed" | "grouped";
  search?: string;
  limit?: number;
  offset?: number;
}

// Function to get products from the database API. Filtering/sorting is done
// server-side (via query params) rather than fetching everything and
// filtering client-side, both for performance and because the API's default
// limit (50) would otherwise silently hide products past the first page.
export const getProducts = async (params: GetProductsParams = {}): Promise<ProductWithCategory[]> => {
  if (typeof window === "undefined") return [];

  try {
    const query = new URLSearchParams();
    if (params.category) query.set("category", params.category);
    if (params.fitment) query.set("fitment", params.fitment);
    if (params.sort) query.set("sort", params.sort);
    if (params.search) query.set("search", params.search);
    query.set("limit", String(params.limit ?? 50));
    if (params.offset) query.set("offset", String(params.offset));

    const response = await fetch(`/api/products?${query.toString()}`, {
      headers: {
        'Cache-Control': 'no-cache',
      },
    });
    if (response.ok) {
      const dbProducts = await response.json();
      if (Array.isArray(dbProducts)) {
        return dbProducts.map(transformDatabaseProduct);
      } else {
        console.error('API returned non-array:', dbProducts);
        return [];
      }
    } else {
      console.error('API error:', response.status, response.statusText);
      return [];
    }
  } catch (error) {
    console.error('Error fetching products from API:', error);
    return [];
  }
};

// Synchronous version for initial load (returns empty array)
export const getProductsSync = (): ProductWithCategory[] => {
  return [];
};

// Export empty array for static products (no longer used)
export const getStaticProducts = (): ProductWithCategory[] => {
  return [];
};

// Export products as empty array initially
export const products: ProductWithCategory[] = [];

// Refresh products
export const refreshProducts = () => {
  return getProductsSync();
};

// Fetches a single product directly by id (GET /api/products/:id) instead of
// pulling the whole catalog and searching client-side — the previous
// implementation meant a product ranked past the default page size couldn't
// be found at all, so any direct/shared link to it would 404.
export const findProduct = async (id: string): Promise<ProductWithCategory | undefined> => {
  if (typeof window === "undefined" || !id) return undefined;

  try {
    const response = await fetch(`/api/products/${id}`, {
      headers: { 'Cache-Control': 'no-cache' },
    });
    if (!response.ok) return undefined;
    const dbProduct = await response.json();
    if (!dbProduct || dbProduct.error) return undefined;
    return transformDatabaseProduct(dbProduct);
  } catch (error) {
    console.error('Error fetching product:', error);
    return undefined;
  }
};

export const DEFAULT_PAGE_SIZE = 24;

export interface PagedResult {
  items: ProductWithCategory[];
  hasMore: boolean;
}

// Fetches one page at a time (rather than a large flat list) so a listing
// can show "Next"/"Previous" instead of one long scrolling grid. Requests
// pageSize+1 items and trims the extra one — if it came back, there's a
// next page — since the API doesn't return a total count to compare against.
export const getProductsPage = async (
  params: Omit<GetProductsParams, "limit" | "offset">,
  page = 1,
  pageSize = DEFAULT_PAGE_SIZE
): Promise<PagedResult> => {
  const offset = (page - 1) * pageSize;
  const items = await getProducts({ ...params, limit: pageSize + 1, offset });
  return { items: items.slice(0, pageSize), hasMore: items.length > pageSize };
};

export const productsByCategory = async (
  slug: string,
  sort: GetProductsParams["sort"] | undefined,
  page = 1,
  pageSize = DEFAULT_PAGE_SIZE
): Promise<PagedResult> => {
  return getProductsPage({ category: slug, sort }, page, pageSize);
};

// Real photo of an actual in-stock item per category (the newest product in
// that category), for use in place of the generic stock-photo illustrations
// in `categories[].img`. A category with no products yet has no entry here —
// callers should fall back to the static illustration in that case.
export const getCategoryImages = async (): Promise<Record<string, string>> => {
  // A category-mixed first batch (the same request the homepage makes, so it's
  // already cached) holds a product from every category - no need to pull the
  // whole catalogue just to find one photo each.
  const all = await getProducts({ sort: "mixed", limit: 100 });
  const images: Record<string, string> = {};
  for (const p of all) {
    if (!images[p.category] && p.image && p.image !== "/placeholder.svg") {
      images[p.category] = p.image;
    }
  }
  return images;
};
