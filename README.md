# Verifica tu vivienda sobria · Check a sober living home (Arizona)

A free, ad-free, zero-tracking, Spanish-first page (Spanish and English) for one reason to arrive: "Me ofrecieron una casa de vida sobria o un tratamiento en Arizona: ¿es seguro?" It writes no legal or medical advice. It boosts official pages: AHCCCS (Arizona's Medicaid agency), ADHS (AZ Care Check and licensing), the Arizona Attorney General, SAMHSA and FindTreatment.gov.

Status: private draft. Not published. Planned address once shipped: https://brianallengit.github.io/verifica-vivienda-sobria-az/

## What is on the page

1. Red flags, each with a "why" and its source. Five of the six come from official AHCCCS pages. "Moved between homes" is **our addition** and is labeled that way on the page (no official list we could read names it).
2. How to check: AHCCCS provider directory, AHCCCS suspension list, ADHS AZ Care Check (has a "Sober Living Homes" filter), professional license boards. Caveats from the sources: ADHS usually cannot share sober living home addresses; lists are not guaranteed; a sober living home is not eligible for AHCCCS payment, so it may not be in the AHCCCS directory.
3. Official numbers and forms: AHCCCS OIG, Arizona AG Medicaid Fraud Control Unit, ADHS complaint form and licensing line, 988, SAMHSA 1-800-662-4357, FindTreatment.gov, the Arizona crisis line.
4. Tribal community members: the AHCCCS Tribal Resources page has a specific contact list (IHS referrals, urban Indian health programs, TRBHAs) and says incentives from a provider are a red flag. The page repeats those numbers and cites it.

Everything is linked, not copied. Wording is ours, paraphrasing the official pages; the facts are in [docs/SOURCES.md](docs/SOURCES.md). Spanish we wrote: [docs/NEEDS-NATIVE-READ.md](docs/NEEDS-NATIVE-READ.md).

## Privacy promise

No cookies, no localStorage, no accounts, no forms, no analytics, no ads, no third-party fonts or scripts. A strict Content Security Policy blocks every outside request. The language choice lives only in the page address (`?lang=en`). GitHub Pages, the planned host, may keep standard visit logs.

## Verification (run before every ship, and again on the day of shipping)

```
python3 tools/build.py            # builds index.html from the data in the file
python3 tools/verify_facts.py     # every phone number and claim is in a saved capture of the official page
./tools/verify_links.sh           # curl -sIL every outside link; only 200 on an official .gov host passes
./tools/audit.sh                  # axe (Chromium 375/1280, WebKit iPhone 15, SE, Pro Max size), overflow 320/375/768, screenshots (Docker)
./tools/dod.sh                    # icons, head and JSON-LD validation, keyboard, text spacing, Lighthouse mobile (run twice the first time)
```

Captures of the official pages (read 2026-11-28) are in `tools/captures/`. Results of the last run: [docs/DEFINITION-OF-DONE.md](docs/DEFINITION-OF-DONE.md) and [docs/LINK-CHECK-2026-11-28.txt](docs/LINK-CHECK-2026-11-28.txt). To re-read a source, open the official page and compare to the capture; if a number changed, change it in `tools/build.py` and in `tools/verify_facts.py` and rebuild.

## Deploy to GitHub Pages (only when the owner says so)

1. Make the repository public. 2. Settings, Pages, branch `main`, folder `/ (root)`. 3. If the address changes, update `SITE_URL` in `tools/build.py` and the URLs in `sitemap.xml`, `robots.txt`, `llms.txt`, `tools/validate.js`, then rebuild.

## License

MIT for the code and the page's own wording, see `LICENSE`. Linked pages belong to their publishers. This page is not affiliated with any of them.
