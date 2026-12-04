import { SITE } from '../consts';

const PATHS = ['/', '/sr/', '/mera/', '/sr/mera/', '/mera/privacy/'];

export function GET() {
  const urls = PATHS.map((p) => `  <url><loc>${SITE}${p}</loc></url>`).join('\n');
  return new Response(
    `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${urls}\n</urlset>\n`,
    { headers: { 'Content-Type': 'application/xml' } },
  );
}
