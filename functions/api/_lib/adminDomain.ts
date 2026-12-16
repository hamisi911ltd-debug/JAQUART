// Admin is served on the main domain now (no more admin.* subdomain) - see the
// routing/redirects change that retired it. Kept as an allowlist (rather than
// removed outright) so a stray preview/staging host still can't hit admin
// endpoints; the pages.dev project domain and local dev hosts are included so
// previews and `wrangler pages dev` keep working.
const ALLOWED_ADMIN_HOSTS = new Set([
  "jaquartautoparts.co.ke",
  "www.jaquartautoparts.co.ke",
  "localhost",
  "127.0.0.1",
]);

function isAllowedAdminHost(hostname: string): boolean {
  return ALLOWED_ADMIN_HOSTS.has(hostname) || hostname.endsWith(".jaquart-auto-parts.pages.dev");
}

export function enforceAdminDomain(request: Request): Response | null {
  const url = new URL(request.url);
  if (!isAllowedAdminHost(url.hostname)) {
    return new Response(JSON.stringify({
      error: "Admin access is only available at jaquartautoparts.co.ke",
    }), {
      status: 403,
      headers: { "Content-Type": "application/json" },
    });
  }
  return null;
}
