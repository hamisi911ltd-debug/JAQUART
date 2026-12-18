import { MessageCircle } from "lucide-react";
import { CONTACT_WHATSAPP } from "@/components/SiteFooter";

const TEMPLATE_MESSAGE =
  "Hi Jaquart Auto Parts, I'd like to ask about a part. Part name/number: \nVehicle model: ";

/** Fixed bottom-right WhatsApp shortcut, shown on every storefront page.
 *  Opens a chat pre-filled with a short inquiry template. */
export const WhatsAppFloatButton = () => (
  <a
    href={`https://wa.me/${CONTACT_WHATSAPP}?text=${encodeURIComponent(TEMPLATE_MESSAGE)}`}
    target="_blank"
    rel="noopener noreferrer"
    aria-label="Chat with us on WhatsApp"
    className="fixed bottom-20 right-4 z-50 flex h-14 w-14 items-center justify-center rounded-full bg-landrover-green text-landrover-green-foreground shadow-lg transition-transform hover:scale-105"
    style={{ bottom: "calc(5rem + env(safe-area-inset-bottom))" }}
  >
    <MessageCircle className="h-7 w-7" fill="currentColor" strokeWidth={1.5} />
  </a>
);
