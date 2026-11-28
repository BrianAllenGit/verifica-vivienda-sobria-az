# Website definition of done: evidence

Run 2026-11-28, Docker only (Playwright 1.49.1, axe-core 4.10.2, Lighthouse 12.2.1). Re-run with `./tools/audit.sh` and `./tools/dod.sh`. Planned address (not live): https://brianallengit.github.io/verifica-vivienda-sobria-az/

- [x] axe-core 0 violations, ES and EN, Chromium 375 and 1280, WebKit iPhone 15 (393), SE (320), Pro Max size (440) (`docs/screenshots/audit-report.txt`).
- [x] No horizontal overflow at 320, 375, 393, 440, 768, 1280; 0 tap targets under 44px; keyboard, focus, text spacing checks pass (`docs/lighthouse/extra.txt`).
- [x] ES default, visible ES/EN switch, `lang` updates, hreflang es/en/x-default; both languages visible with JavaScript off.
- [x] Title, description, canonical, robots, sitemap, JSON-LD (Organization, WebSite, WebPage, ItemList matching visible links), og and twitter tags, og-image 1200x630, llms.txt, icons, manifest (`docs/lighthouse/validate.txt`).
- [x] Lighthouse mobile, both languages: performance 100, accessibility 100, best practices 100, SEO 100.
- [x] Zero tracking, strict CSP, no third-party requests (the audit fails on any).
- [x] Every phone number checked against a saved capture of the official page (`python3 tools/verify_facts.py`); every outside link `curl -sIL` 200 on a .gov host (`docs/LINK-CHECK-2026-11-28.txt`); one SAMHSA link is intermittently a bot challenge (see SOURCES.md).
- [ ] Not machine-verifiable: native Spanish read, a human read of every fact, real screen reader pass, real-device phone test, Facebook and X link debuggers, Google Rich Results Test.
- [ ] The page is very long on a phone (about 15,800 px at 393 wide, with the large text size); a human should judge whether to shorten.
