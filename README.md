# Wholesale Gods

A static wholesale showroom with a black-and-gold identity, the supplied delivery campaign film, department elevator transitions, and a source-backed clothing and fragrance collection.

[Live client showroom](https://www.wholesalegods.net/) · [Client repository](https://github.com/KJ-Godz/wholesalegodz)

## Run locally

Requires Node.js 22.13 or later (or Node.js 24+) and Python 3.9 or later.

```sh
npm ci
npm start
```

Open [the showroom](http://127.0.0.1:4173), [the dispatch sequence](http://127.0.0.1:4173/?play=1#campaign), [the logo collection](http://127.0.0.1:4173/brand.html), or [the supplied-photo library](http://127.0.0.1:4173/sources.html).

The server serves `dist/` on port 4173 with caching disabled for local review. No API keys, accounts, or environment variables are required. To deploy, serve `dist/` as the static website root; there is no compilation step. The committed `vercel.json` sets this output directory and skips installation/build commands, so GitHub-connected Vercel deployments publish the website instead of the repository root. It contains no account credentials.

## Project files

- `dist/`: complete website, local animation library, SVG logos, and product imagery.
- `catalog/`: portable product records, supplied-photo inventory, curation decisions, and individual garment preparation records.
- `scripts/build_catalog.py`: rebuilds the two public JavaScript datasets using the committed catalog records and existing studio images.
- `scripts/check_showroom.cjs`: application and animation-controller regression checks.
- `scripts/serve.py`: local preview server.
- `brand/build_identity.py`: vector logo generation source; regenerating the logos requires fontTools and macOS Bodoni 72. The exported SVGs work independently of installed fonts.

## Collection and features

The collection includes 284 records and 286 prepared studio images, with 194 supplied source files and one retailer bottle reference for comparison. The 44 November arrivals appear first. Tracksuit tops and trousers have separate cards; reverse and supporting photos are grouped with their garment. Shared garments are unisex. The Kids clothing assortment awaits confirmed products and sizing. The Fragrance category includes the supplied December references; Tech awaits supplied products.

Department transitions, category and style filters, global search, product details, source-photo comparisons, persistent selection bags, and CSV selection requests are included. The branded hoodie design reference cannot be added to a selection request. Supplied unit pricing is shown where documented; unpriced items display Price on request. Sizes, materials, authenticity, and availability require confirmation; this is a selection showroom, not a payment checkout.

Studio images were prepared from supplied photographs and may reconstruct obscured details. Compare the originals for exact artwork and construction. Production packshots and verified catalog data are still needed before commerce use.

## Delivery campaign

The active hero plays the supplied 31.375-second film using a native HTML video element. Its web export is H.264, 1280 × 720, muted, and about 5.5 MB, with the MP4 metadata placed first for streaming. The original `.m4v` master is preserved outside the public website. A real frame from the film is used for the poster and reduced-motion presentation.

The film starts automatically, loops, and plays inline without playback buttons, speed controls, scrubbing, time counters, picture-in-picture or fullscreen controls. Startup keeps one pending playback request and retries automatically when media becomes ready, after interrupted attempts, and on browser-page restoration. Scrolling and shopping remain available. The controller pauses video offscreen or in background tabs and resumes it when visible. The optional reduced-motion setting is in the footer rather than the hero, and shows the poster without loading video initially. The older campaign-review preference does not govern the new film; current accessibility choices and the operating-system preference remain respected. Autoplay rejection and media errors retain the poster and the working collection.

Desktop and mobile both show the complete 16:9 frame, with contained video against the brand background. Mobile editorial copy and navigation sit outside the action rather than covering faces, the package or truck branding. A separate portrait edit could fill more phone height, but is not required to see the complete supplied film.

Earlier CSS 3D, Canvas and video implementations remain in Git history or inactive reference files. The main page no longer loads GSAP.

The final crown/WG/globe/truck artwork is preserved unchanged in `dist/assets/logo-final-approved.png`. Native SVG web adaptations provide compact, full and single-ink placements. `brand.html` distinguishes the approved original from these adaptations. Manufacturing artwork and physical foil/print finishes need specialist verification.

The phone layout hides the presentation-switching strip above the logo and uses larger touch targets, compact navigation, horizontally scrollable filters, responsive product dialogs, and a contained delivery film.

## Development checks

```sh
npm run build:catalog
npm test
```

Checks cover catalog assets, all three showroom modes, department routing, empty Kids, search and filtering, original-photo comparison, bag persistence, CSV output, source-library grouping, native video settings, repeated loops, delayed playback races, autoplay rejection, MP4 streaming layout, visibility resume, reduced-motion preferences, asset failures, and focus restoration. These use jsdom and do not replace a visual review in a real browser.

`npm run test:legacy-render` optionally renders the archived Canvas implementation into ignored local review files; it does not verify the active native-video hero.

Hosting account settings, credentials, installed dependencies, local generation logs, and review archives are excluded from Git. Preserve the bundled GSAP copyright and license notice; see `dist/vendor/README.md`.

The current production domain is `https://www.wholesalegods.net`. The homepage, supplied-film assets, poster, logo, styling and HTTP byte-range streaming were verified on that domain. The old `wholesalegodz.vercel.app` preview address is no longer available. Physical iOS/Android playback remains to be verified.

## Current campaign integration

The approved final logo, consistent native SVG arrows, supplied delivery film, customer-facing department copy, and stronger elevator transitions are integrated together. See `docs/campaign-video-handoff.md` for media details.

The lift lives outside the inert browsing page, preloads its department imagery, masks previous sections during travel, and releases focus/scroll locks on normal arrival, the Enter department shortcut, Escape, reduced-motion changes, tab visibility changes and image-load failures. Regression checks exercise those paths.

The local server supports complete, partial, suffix and open-ended byte requests so native video can stream in the local preview. `npm test` includes those protocol checks with isolated synthetic media.

Browser visual testing of this edit remains pending because a saved localhost browser permission blocks agent access. The film and poster were inspected offline, the complete media file decoded successfully, and the application/controller and streaming checks passed. Native iPhone/Safari and Android/Chrome playback still require device verification.

## November arrivals

The November 9 supplied batch adds 69 source records and 44 individual studio portraits (1000 × 1333 WebP, approximately 2.94 MB combined), prepared using the built-in image_gen tool to match the existing ivory background, soft shadows and textile lighting. The previous 97 records and their reference numbers remain intact. The collection starts with the new arrivals. Hoodies, jackets, outerwear, shorts and trousers are available in the shared Men/Women selection.

The new product viewer includes SVG photo arrows, swipe and keyboard navigation through all linked source views. Two vertical-letter hoodies are shown from the supplied back view and explicitly say the front is unconfirmed. Studio images can reconstruct hidden fabric or small artwork, so all remain labeled as studio edits with source comparison. One source contains a phone notification; its public reference uses a clean equivalent supplied view, with that substitution recorded. Download originals were left untouched.

Curation is in `catalog/november-studio-jobs.json`; all source mappings are in `catalog/november-sources.json`; the complete final prompt set and output asset paths are in `catalog/november-image-prompts.json`. High-resolution generation outputs and private local review sheets are excluded from publication.

## December pricing review

`catalog/pricing.json` stores the supplied USD prices for 77 records. Exact 1–9 / 10+ instructions take priority over earlier resale estimates. Same-style colors inherit their price unless individually specified; those assumptions are recorded for client review. The green floral hoodie uses the midpoint of its color-specific new-resale estimate. Quantity breaks apply per product/color. Cards, product details, buyer bag and CSV exports show pricing; quantity changes recalculate the per-unit quote and line amount.

[Client price list](docs/pricing/client-price-list.txt) documents every applied price, its source, low-end and midpoint alternatives, superseded instructions, unmatched garments, and the 64 records still awaiting prices (including one unsellable design reference). `catalog/price-options.json` holds the editable range alternatives. `npm run build:catalog` regenerates both website data and this list. Production deployment follows the GitHub-connected Vercel flow described above. Browser visual review was blocked by the desktop browser connection requiring an app update; automated pricing and showroom tests passed.

## December fragrance collection

The December 12 batch adds 143 fragrance entries from 73 supplied screenshots, with 143 individual studio images generated using the built-in image_gen tool. Existing WG-001 through WG-141 references remain unchanged; the new entries use WG-142 through WG-284 and retain the supplied A-numbers. Repeated views link to the same entry, with uncertain variants kept explicitly labeled. The two visible Polo references are classified as men’s products and Baby Dior as a children’s fragrance; the Kids clothing assortment remains empty.

The batch contains 131 supplied or researched reference prices and 12 entries awaiting identification or a matching size, edition or set price. Some researched prices are explicitly conditional on the reference size. These are client-review prices, with no invented bulk discounts. Clothing pricing from the earlier work is preserved. Supplier-number search, fragrance style filters, product details, source comparisons, bag quotes and CSV exports include the new records.

- [Fragrance inventory and price list](docs/fragrance/fragrance-inventory-price-list.txt): all entries, price sources, low/midpoint options and every supplied screenshot.
- [Complete client price list](docs/pricing/client-price-list.txt): clothing and fragrance pricing together.
- `catalog/fragrance-products.json`: editable product identities and pricing.
- `catalog/fragrance-image-prompts.json`: exact built-in generation prompts and final asset paths.
- `dist/assets/catalog/studio/fragrance-a*.webp`: 1000 × 1333 studio images.
- `dist/assets/catalog/fragrance/source/`: the 73 unchanged supplied screenshots plus one retailer bottle reference replacing the blank A149 image.

`npm run build:catalog` rebuilds the collection and both lists. Generated assets must be present; the builder fails before writing the new catalog if any are missing. High-resolution outputs and the machine-local import journal remain outside versioned deliverables. Image review uses contact sheets; browser layout review remains blocked by the desktop browser connection requiring an app update. The committed dist/ directory is the deployment artifact.
