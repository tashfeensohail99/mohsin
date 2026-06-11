# DAAC Festify Website — Launch Guide

Built June 2026 · Static site, no build step required to host — upload the **`site/`** folder as-is.
To edit content later: change `_src/build.py` and re-run `python _src/build.py` (regenerates all pages
consistently), or edit the HTML files directly for one-off tweaks.

## What's inside `site/`

11 pages (home, about, services, festivals, impact, partners, media, contact, privacy, accessibility, 404),
self-hosted subset WOFF2 brand fonts (~80KB total), inline SVG artwork (no stock photos), `robots.txt`,
`sitemap.xml`, `site.webmanifest`, favicon set, OG social image. Total weight ≈ 1MB; no frameworks,
no external requests except the Google Maps embed on the contact page.

## Launch checklist (≈1 hour total)

1. **Register the domain** — `daacfestify.ca` at a CIRA-accredited registrar
   (CIRA's Canadian Presence Requirement is satisfied by the Ontario corporation — choose
   "Corporation (Canada or Canadian province/territory)" during registration and have the
   corporation number 1001542523 handy). Also register `daacfestify.com` and redirect it.

2. **Host** (pick one, all have free tiers):
   - **Cloudflare Pages** (recommended): create project → "Direct upload" → drag the `site/` folder →
     add custom domain `www.daacfestify.ca` (+ apex redirect). SSL automatic.
   - **Netlify**: drag `site/` onto the dashboard. Bonus: the contact form is already
     Netlify-ready (`data-netlify="true"`) — after the first deploy, add the attribute
     `data-netlify-live` to the form tag in `contact.html` (or remove the JS mailto fallback),
     set form notifications to `admin@daacfestify.ca`, and submissions arrive by email with
     built-in spam filtering on top of our honeypot.

3. **Email** — create `admin@daacfestify.ca` (Zoho Mail free tier or Google Workspace).
   Set up SPF/DKIM records at the registrar so mail doesn't land in spam.

4. **Contact form wiring** (if NOT using Netlify): replace the form `action` with a
   [Formspree](https://formspree.io) endpoint (free tier) — one line change in `contact.html` —
   or keep the built-in mailto fallback (the JS already composes an email to admin@ when no
   form backend is present).

5. **After DNS is live, verify:** all 8 nav pages, the contact form (send a test), the Google
   Map renders, `https://www.daacfestify.ca/sitemap.xml` loads, and favicon shows in the tab.

6. **Search Console** — add the property at search.google.com/search-console, verify via DNS,
   submit `sitemap.xml`. Also create a free Google Business Profile for the registered office
   address once the phone number is real.

## Placeholders still in the site (replace before launch)

| Placeholder | Where | Replace with |
|---|---|---|
| `+1 (905) 000-0000` | topbar-adjacent footer, contact page, JSON-LD | real business number |
| `@daacfestify` social handles | media page | live handles when created |
| Founder portrait | about page (styled placeholder card) | professional headshot |

Phone number lives in `_src/build.py` (`TEL = ...`) — change once, re-run the build.

## Quality notes (already handled)

- WCAG 2.1 AA: skip link, keyboard navigation, focus rings, semantic landmarks, contrast-checked
  palette, `prefers-reduced-motion` respected, alt text everywhere.
- SEO: unique titles/descriptions per page, canonical URLs, Open Graph + Twitter cards,
  `Organization` JSON-LD with the corporation number on every page, XML sitemap.
- Performance: self-hosted subset fonts with `font-display:swap` + preload, zero JS frameworks,
  SVG-only graphics — Lighthouse should land 95+ in all categories.
- The site never mentions immigration — credibility is carried by the legal identity
  (corporation number, registered office, BCA Ontario) visible on every page.
