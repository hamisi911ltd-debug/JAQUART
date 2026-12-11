// Admin panel is restricted to its own subdomain.
const ALLOWED_ADMIN_HOSTS = new Set([
  "admin.jaquartautoparts.co.ke",
  "localhost",
]);

export function enforceAdminDomain(request: Request): Response | null {
  const url = new URL(request.url);
  if (!ALLOWED_ADMIN_HOSTS.has(url.hostname)) {
    return new Response(JSON.stringify({
      error: "Admin access is only available at admin.jaquartautoparts.co.ke",
    }), {
      status: 403,
      headers: { "Content-Type": "application/json" },
    });
  }
  return null;
}
