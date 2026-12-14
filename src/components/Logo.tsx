import logo from "@/assets/jaquart-logo.png";

export const Logo = () => (
  <div className="flex items-center gap-2">
    <img
      src={logo}
      alt="Jaquart Auto Parts Limited"
      className="h-14 w-auto shrink-0 object-contain sm:h-20"
    />
  </div>
);
