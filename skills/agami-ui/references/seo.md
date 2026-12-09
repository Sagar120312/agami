# SEO

Every public page Agami builds should be easy for search engines and AI search to find, read, trust and show well. Google's AI features (AI Overviews, AI Mode) use the same foundations as normal search: an indexable page that can show with a snippet, crawlable content, good page experience, and original, useful content. There is no separate "AI SEO" trick.

Skip this file for pages behind a login (app screens, admin): add `noindex` there and move on.

## 1. Rendering: content in the HTML

- Main content, headings, links and metadata must be in the HTML the server sends. Prefer static generation (SSG) or server rendering (SSR); pure client-side rendering only for logged-in apps.
- Next.js: App Router server components, `generateMetadata`, `generateStaticParams`. Astro, Nuxt, SvelteKit, Remix: use their SSR/SSG defaults.
- Never hide main content behind a click, a tab that loads on demand, a scroll trigger, a cookie wall or a permission prompt. Collapsed content (accordions, tabs) is fine if it is in the HTML.
- Use the History API for routes; never `#fragments` for different content.
- Content still readable with JavaScript off. Test with "view source", not DevTools.

## 2. URLs and crawling

- Short, readable, lowercase, hyphenated URLs that describe the page: `/pricing`, `/blog/invoice-reminders`. One URL per piece of content.
- Every page reachable through real `<a href>` links (no JS-only navigation). Descriptive anchor text, never "click here".
- `<link rel="canonical">` with the absolute preferred URL on every page; choose www or not, https always, trailing slash or not, and redirect the rest (301).
- `robots.txt` that allows crawling of public pages and CSS/JS, and lists the sitemap. Never block resources needed to render.
- `sitemap.xml` with canonical, indexable URLs only and real `lastmod` dates; generate it at build.
- `noindex` on thin or private pages (search results, filters, thank-you pages, staging). Staging sites are password-protected or `noindex`, never live and indexable.
- Real 404 status for missing pages (a designed 404 page with search and helpful links); never a "soft 404" that returns 200.
- Paginated lists use plain links to page 2, 3…; infinite scroll also exposes paginated URLs.
- Faceted filters: only index combinations people search for; canonical or `noindex` the rest.

## 3. The head of every page

```html
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Invoice reminders that send themselves | Brand</title>
  <meta name="description" content="Brand chases late invoices for freelancers with polite, automatic reminders. Free for 10 clients.">
  <link rel="canonical" href="https://example.com/invoice-reminders">
  <meta property="og:type" content="website">
  <meta property="og:title" content="Invoice reminders that send themselves">
  <meta property="og:description" content="Polite, automatic reminders for freelancers.">
  <meta property="og:url" content="https://example.com/invoice-reminders">
  <meta property="og:image" content="https://example.com/og/invoice-reminders.png">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="/favicon.ico" sizes="32x32">
  <link rel="icon" href="/icon.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png">
  <link rel="manifest" href="/manifest.webmanifest">
  <meta name="theme-color" content="#141415">
</head>
```
- **Title:** unique per page, the main topic first, brand last, about 50-60 characters.
- **Meta description:** unique, a plain summary of what the page offers in about 140-160 characters. Not a ranking factor, but it is often the snippet.
- **Open Graph image:** 1200x630, real screenshot or designed card, text readable at small size. One per important page.
- Never disable zoom (`user-scalable=no`, `maximum-scale=1`): it hurts accessibility and mobile usability.

## 4. Content structure

- Exactly one `<h1>` that matches the page's main topic; headings in order (h2, h3), describing what follows. Design styles headings; tags follow meaning, not size.
- Semantic landmarks: `<header>`, `<nav>`, `<main>`, `<article>`, `<section>` with headings, `<aside>`, `<footer>`. Lists as `<ul>/<ol>`, tables as `<table>` with `<th>`.
- The words people search for appear naturally in the title, h1, first paragraph, headings and image alt text. Write for people: no keyword stuffing, no hidden text, no doorway pages, no mass-produced near-duplicate pages for query variations (Google treats that as scaled content abuse).
- Original, first-hand content with a clear point of view; real facts, prices, places, people. Keep facts current and update pages when things change.
- Make the main content easy to tell apart from nav, ads and boilerplate.
- Answer likely questions on the page itself (a short FAQ where it truly helps, in visible HTML).
- Show who is behind the site: an about page, real contact details, author names and dates on articles.
- Internal links: every important page gets links from related pages; breadcrumbs on deep sites; related content at the end of articles.
- Design must not shrink content into nothing: a landing page with 80 words per screen still needs enough real text in total to explain the offer. Put depth in supporting sections and subpages rather than cutting it.

## 5. Images and video

- Real `<img>` (or `<picture>`) for meaningful images, never CSS backgrounds for content images.
- Descriptive `alt` (what the image shows and why it matters); `alt=""` for decoration.
- Descriptive file names (`invoice-reminder-email.webp`, not `IMG_2041.png`).
- Modern formats: AVIF or WebP with fallbacks; `srcset` and `sizes` for responsive sizes; explicit `width` and `height`.
- The hero (LCP) image: not lazy, `fetchpriority="high"`, preloaded if it is a CSS or late-discovered image. Everything below the fold: `loading="lazy"`.
- Video: a crawlable page per important video, `<video>` with a poster and captions, `VideoObject` structured data.
- Image sitemaps or image entries in the sitemap for image-heavy sites.

## 6. Structured data (JSON-LD)

Add what truly describes the page; it powers rich results. It is not required for AI features and there is no special "AI" markup. Never mark up content that is not visible on the page.

| Page | Types |
|---|---|
| Every site | `Organization` (name, url, logo, sameAs), `WebSite` |
| Local business | `LocalBusiness` with address, geo, opening hours, phone |
| Product / pricing | `Product` with `offers` (price, currency, availability); reviews only if real |
| Article / blog | `Article` or `BlogPosting` with author, datePublished, dateModified, image |
| Deep pages | `BreadcrumbList` |
| Events | `Event` |
| Courses, jobs, recipes, software | `Course`, `JobPosting`, `Recipe`, `SoftwareApplication` |

```html
<script type="application/ld+json">
{"@context":"https://schema.org","@type":"Organization","name":"Brand","url":"https://example.com","logo":"https://example.com/logo.png","sameAs":["https://www.instagram.com/brand"]}
</script>
```
Validate with Google's Rich Results Test and the Schema.org validator.

## 7. Page experience and Core Web Vitals

Good at the 75th percentile of real visits: **LCP ≤ 2.5s, INP ≤ 200ms, CLS ≤ 0.1.**

- **LCP:** fast server (CDN, caching, static where possible); the hero image or headline is the LCP element, small and prioritised; no render-blocking scripts; fonts preloaded with `font-display: swap`; never a loader screen hiding the hero.
- **INP:** keep the main thread free; split and defer JavaScript; load heavy widgets (3D, maps, chat, editors) after first paint or on interaction; break long tasks; avoid big re-renders on each keystroke.
- **CLS:** width and height on images, video and embeds; reserve space for ads, banners, cookie notices and late content; size-matched fallback fonts; never insert content above what the user is reading.
- Mobile-first: the mobile page has the same content, headings, metadata and structured data as desktop.
- HTTPS everywhere; no intrusive interstitials covering content on load.
- Measure with PageSpeed Insights (field data), Lighthouse and the `web-vitals` library.

## 8. International and local

- `lang` on `<html>`; `hreflang` alternates for translated pages, each page linking to all versions and itself; one URL per language (`/hi/`, `/en/`), never auto-redirect by IP.
- Local businesses: consistent name, address and phone everywhere; a Google Business Profile; a page per location.

## 9. AI search and assistants

- Same rules as above. Google says `llms.txt`, special AI files, chunking pages or rewriting for AI are not needed for Google Search. Adding `llms.txt` for other tools is harmless but optional.
- Make pages quotable: clear headings, direct answers near the top of sections, facts with sources, up-to-date dates.
- Control snippets with `nosnippet`, `data-nosnippet`, `max-snippet` or `noindex` where needed.
- Shops: product data in a Merchant Center feed, matching the page's structured data.

## 10. Launch checklist

- [ ] Server-rendered or static HTML with the main content, h1 and links
- [ ] Unique title and meta description; canonical; OG and Twitter tags; favicon set; manifest
- [ ] One h1, ordered headings, semantic landmarks
- [ ] robots.txt, sitemap.xml, real 404, redirects to one canonical host
- [ ] Alt text, descriptive file names, modern image formats, sized images
- [ ] JSON-LD for Organization/WebSite plus page-specific types, validated
- [ ] LCP ≤ 2.5s, INP ≤ 200ms, CLS ≤ 0.1 on mobile
- [ ] Internal links between related pages; breadcrumbs where deep
- [ ] `lang` and hreflang where translated
- [ ] Staging is noindex or protected; production is not
- [ ] Submit the sitemap in Google Search Console (and Bing Webmaster Tools); check the URL Inspection rendered HTML
