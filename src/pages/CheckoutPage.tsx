import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { PageShell } from "@/components/PageShell";
import { useShop } from "@/store/shop";
import { CheckCircle2, MessageCircle } from "lucide-react";
import { CONTACT_WHATSAPP } from "@/components/SiteFooter";

const CheckoutPage = () => {
  const { cart, cartTotal, clearCart } = useShop();
  const navigate = useNavigate();
  const [sent, setSent] = useState(false);

  if (cart.length === 0 && !sent) {
    return (
      <PageShell title="Checkout" noIndex>
        <p className="rounded-xl bg-card p-6 text-center text-sm text-muted-foreground shadow-card">Your cart is empty.</p>
      </PageShell>
    );
  }

  if (sent) {
    return (
      <PageShell title="Order sent" noIndex>
        <div className="rounded-2xl bg-card p-8 text-center shadow-elevated">
          <CheckCircle2 className="mx-auto h-14 w-14 text-success" />
          <h2 className="mt-3 text-xl font-extrabold">Asante sana!</h2>
          <p className="mt-1 text-sm text-muted-foreground">
            Your order was opened in WhatsApp. Send the message and our team will confirm availability, payment and delivery with you directly there.
          </p>
          <div className="mt-5 flex justify-center">
            <button
              onClick={() => navigate("/")}
              className="rounded-full gradient-accent px-6 py-2.5 text-sm font-bold text-accent-foreground shadow-accent"
            >
              Continue shopping
            </button>
          </div>
        </div>
      </PageShell>
    );
  }

  const orderViaWhatsapp = () => {
    const lines = cart.map(({ product, qty }) =>
      `• ${product.title} x${qty} - KES ${(product.price * qty).toLocaleString("en-KE")}`
    );
    const message = [
      "Hello Jaquart, I'd like to order:",
      ...lines,
      "",
      `Total: KES ${cartTotal.toLocaleString("en-KE")}`,
      "",
      "Please confirm availability, payment and delivery.",
    ].join("\n");

    window.open(`https://wa.me/${CONTACT_WHATSAPP}?text=${encodeURIComponent(message)}`, "_blank", "noopener,noreferrer");
    clearCart();
    setSent(true);
  };

  return (
    <PageShell title="Checkout" noIndex>
      <div className="min-h-screen pb-4">
        <div className="max-w-lg mx-auto space-y-3">
          <div className="rounded-lg lg:rounded-xl bg-card p-3 lg:p-4 shadow-card">
            <h2 className="text-sm lg:text-base font-bold mb-2 lg:mb-3">Order Summary</h2>
            <ul className="space-y-1.5 lg:space-y-2 text-xs lg:text-sm max-h-64 overflow-y-auto">
              {cart.map(({ product, qty }) => (
                <li key={product.id} className="flex justify-between gap-2 py-1">
                  <span className="line-clamp-2 text-xs">{product.title} × {qty}</span>
                  <span className="shrink-0 font-bold text-xs">KES {(product.price * qty).toLocaleString()}</span>
                </li>
              ))}
            </ul>
            <div className="mt-2 lg:mt-3 flex justify-between border-t border-border pt-2 lg:pt-3 text-sm lg:text-base font-bold">
              <span>Total</span>
              <span className="text-accent">KES {cartTotal.toLocaleString()}</span>
            </div>
          </div>

          <div className="rounded-lg lg:rounded-xl bg-card p-3 lg:p-4 shadow-card text-sm text-muted-foreground">
            We don't take payment or delivery details here. Place your order on WhatsApp and our team will confirm
            availability, payment (M-Pesa) and delivery with you directly there.
          </div>

          <button
            onClick={orderViaWhatsapp}
            className="flex w-full items-center justify-center gap-2 rounded-full bg-green-600 py-2.5 lg:py-3 text-sm lg:text-base font-bold text-white shadow-accent hover:bg-green-700 transition"
          >
            <MessageCircle className="h-4 w-4" /> Order via WhatsApp
          </button>
        </div>
      </div>
    </PageShell>
  );
};

export default CheckoutPage;
