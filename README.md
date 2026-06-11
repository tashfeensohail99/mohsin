# DAAC Festify Culture Works Canada — Website

Official website for **DAAC FESTIFY CULTURE WORKS CANADA LTD.** (Ontario Corporation No. 1001542523),
a multicultural festival production and event management company based in Mississauga, Ontario.

🌐 Live: https://www.daacfestify.ca

## Stack

Static HTML/CSS/JS — no framework. Served by a tiny zero-dependency Node server (`server.js`)
so it runs anywhere that supports Node, including Railway.

```
site/            the website (11 pages + assets, fonts, favicon, sitemap, robots)
server.js        zero-dependency static file server (reads $PORT)
package.json     "npm start" -> node server.js
railway.json     Railway build/deploy config (Nixpacks)
_src/build.py    page generator — edit + re-run to regenerate site/*.html
DEPLOY.md        full launch guide (domain, hosting, email, forms)
```

## Run locally

```bash
npm start            # serves ./site on http://localhost:3000
# or:  PORT=8080 npm start
```

## Deploy (Railway)

Nixpacks detects `package.json`, installs (no dependencies), and runs `node server.js`.
Railway provides `PORT`; the server binds `0.0.0.0`. See `DEPLOY.md` for domain + email setup.

---

© 2026 DAAC FESTIFY CULTURE WORKS CANADA LTD. · Ontario Corporation No. 1001542523
