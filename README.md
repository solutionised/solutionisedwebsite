# solutionised.com website

The static site for www.solutionised.com. Same layout as the 2025 site (navy header bar, photo hero, grey body, bordered cards, black expertise panel, black call-to-action band), with updated content for aylanex and Diarynex.

No cookies, no tracking, no third-party scripts. Fonts (Montserrat, Inter, SIL Open Font License) are served from the site itself.

## Before going live: check these

1. **Logo**: `assets/logo-white.png` (header, on navy) and `assets/logo-blue.png` (footer) are made from the Solutionised Ltd logo. Icons: `favicon-32.png`, `apple-touch-icon.png`, `icon-512.png`. Share image: `share.png`.
2. **Hero photo** (optional): the hero uses a navy gradient. To add a photo, put a licensed image at `assets/hero.jpg` and add `.hero { --hero-image: url("hero.jpg"); }` to `assets/styles.css`. Don't reuse the old site-builder stock photo unless you hold the licence.
3. **aylanex modules** (`aylanex/`): risk assessments, change management, compliance monitoring, access centre, carbon measurement (founding members), reports and printing. Remove anything not live.
4. **Legal drafts**: privacy notice and website terms are marked "Draft for review". Ask your solicitor to check them, then remove the draft lines.
5. **Contact**: email only for now. A contact form can be added later as an Azure Function with Cloudflare Turnstile.

## Deploy: Azure Static Web Apps behind Cloudflare

1. Create a private GitHub repo, `solutionised/solutionisedwebsite`, and add these files at the root.
2. In the Azure portal (bernard.admin@), create a **Static Web App**, Free plan, linked to that repo, branch `main`. Build preset **Custom**, app location `/`, no output location, no API.
   Azure adds a GitHub Actions workflow: every pull request gets a preview address, and merging to `main` goes live.
3. Check the Azure address (`*.azurestaticapps.net`): pages, redirects (try `/PRISMA/` and `/Contact-Us/`) and the 404 page.
4. In Cloudflare (DNS for solutionised.com already moved, with email records checked):
   - `www` → CNAME to the Azure address, **DNS only** (grey cloud) at first.
   - In Azure, Custom domains → add `www.solutionised.com`, wait for it to be validated.
   - Apex `solutionised.com`: add it in Azure with TXT validation, or use a Cloudflare redirect rule from `solutionised.com/*` to `https://www.solutionised.com/$1` (301).
   - Once Azure shows both as ready, switch the `www` record to **Proxied** (orange cloud). SSL/TLS mode **Full (strict)**, Always Use HTTPS on.
5. After launch: Google Search Console and Bing Webmaster Tools (submit `sitemap.xml`), UptimeRobot, securityheaders.com, Lighthouse. Optional: Cloudflare Web Analytics (cookie-free; the security policy already allows it).
6. Cancel the Namecheap hosting plan after a clean week. Keep the old-site backup zip.

## Files

- `staticwebapp.config.json`: 301 redirects from every old page, security headers, 404 page
- `.well-known/security.txt`: security contact (expires 1 Dec 2027; renew before then)
- `robots.txt`, `sitemap.xml`
- `build/build.py`: generates every page. Edit content there and run `python3 build/build.py`. `--preview` makes a copy whose links work when opened from disk.

## Live set-up and checks (20 Dec 2026)

- Live at https://www.solutionised.com. `solutionised.com` redirects to www (Cloudflare redirect rule "Root to www", 301).
- Azure Static Web App: **rg-solutionised-website** (resource group rg-solutionised-website, East US 2, Free plan). Default address: purple-wave-082a4be0f.8.azurestaticapps.net.
- Cloudflare DNS: `www` CNAME → purple-wave-082a4be0f.8.azurestaticapps.net (Proxied); `solutionised.com` A (Proxied, only used for the redirect). SSL/TLS **Full (strict)**, Always Use HTTPS on. Email records (Microsoft 365) stay **DNS only**.
- **Certificate check, May 2027:** the Azure certificate for www.solutionised.com expires **21 June 2027** and should renew itself. In May 2027 check Azure → rg-solutionised-website → Custom domains: the expiry date should have moved on. If it hasn't, set the Cloudflare `www` record to DNS only (grey cloud) for a day so Azure can renew, then turn the proxy back on.

## To do: Aylanex videos (noted 20 Dec 2026)
- Replace the demo-preview videos in `assets/media/aylanex/` with real recordings from the Carriages selling demo (demo.aylanex.com) once the Carriages login is approved and the Lane T and Monday releases are in. Keep the same file names (`{module}-{my|editor|admin}.mp4` and `.jpg`) so the pages pick them up.
- In the new videos, write the name as **Aylanex** with a capital A (the current previews show "aylanex" in lower case). Web addresses stay lower case.
- About page: when Diarynex is in production on www.diarynex.com, change the heading "Flagship products we're proud to showcase" to "Live products we're proud to showcase" if wanted (owner, 20 Dec 2026).
