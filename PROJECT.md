# Standard Horizon Russia — Project Record

Updated: 2026-11-25. This document records approved decisions from project discussions. **The live files in `main` are authoritative for implemented code; verify filenames and behavior against GitHub before changing anything.**

## Repository and deployment
- Repository: https://github.com/myprotasov-tech/standard-horizon-website
- Working branch: `main` (do not create additional branches without a reason).
- Published site: https://myprotasov-tech.github.io/standard-horizon-website/index.html
- Site language: Russian. Brand: Standard Horizon. Distributor: КОМПАС-Р.
- Known project assets include HTML, CSS, JS and image assets. Confirm actual paths from repository tree; do not assume page filenames.

## Approved homepage
- Header: approved brand/distributor logo; navigation «Главная», «Каталог», «Где купить», «О бренде»; red «СТАТЬ ДИЛЕРОМ» button.
- Hero: daytime sailing yacht; heading «МОРСКИЕ УКВ РАДИОСТАНЦИИ», subtitle «для яхт, катеров и коммерческого флота»; benefits «Мировой бренд», «Современные технологии», «Премиальное качество», «Широкий модельный ряд»; CTA «Получить консультацию».
- Two linked category tiles: portable (HX891 in water, no red elements) and fixed-mount (GX2410 in helm).
- Brand block: daytime yacht, text on right, white-outline «Подробнее» button.
- Featured catalog: GX1400, GX6000E, HX320E, HX400 IS; front-facing black product photos.
- Footer: Catalog (portable/fixed), Information (brand/where to buy), Feedback (consultation/dealer); copyright © 1992–2026 КОМПАС-Р. Use the approved footer logo and alignment.

## Catalog
- Title: «Каталог радиостанций»; description «Морские УКВ радиостанции».
- Portable order: HX40E, HX210E, HX320E, HX380, HX400 IS, HX891BT/E.
- Fixed-mount order: GX1400, GX2410GPS/E, GX6000E.
- GX2400GPS/E is discontinued; use GX2410GPS/E as replacement in the active catalog.

## HX40E product page
- Large HX40E photo, name, six feature highlights: 6 W, IPX7, FM receiver, ultra-compact design, Li-ion 1850 mAh, audio accessories. Button «Запросить документацию».
- Sections: «Описание», «Характеристики», «Аксессуары и комплектация».
- Description covers channel 16, USA/International/Canadian channels, scanning, Dual/Triple Watch, IPX7 (1 m / 30 min), desktop charger, accessories, and non-floating body (buoyancy only with SHC-29).
- Accessories heading «Комплектация» instead of «Входит в комплект».
- Intro to accessories: formal phrasing about original Standard Horizon and YAESU components compatible with HX40E.
- Final note: «Производитель оставляет за собой право изменять комплектацию и перечень совместимых аксессуаров без предварительного уведомления.»
- Do not restore removed SAD-25/SAD-23 accessory entries or the deleted placeholder note about future photos.

## Navigation and quality rules
- Header/footer navigation must be functional; logo links to homepage.
- Breadcrumbs «Каталог / Портативные радиостанции / HX40E» should link at appropriate levels.
- Homepage category tiles link to the corresponding catalog sections.
- Never replace approved imagery or design while fixing a navigation bug.
- Remove internal editorial phrases such as “Standard Horizon homepage — approved snapshot 2026-11-23; footer wording updated” from public pages.
- Use regular upright fonts and standard short hyphens in copy where agreed.

## Current task / needs verification
- **2026-11-25:** User reports header shifts when navigating between homepage and catalog.
- Catalog header used a separate logo asset and catalog-only geometry overrides. Updated `catalog/index.html` in `main` (commit `ee4ea90`) to use the exact same embedded logo as the homepage and removed catalog-only logo geometry CSS.
- **2026-11-25 follow-up:** Source comparison found homepage-only header typography and spacing overrides missing from catalog. Added matching header rules to `catalog/index.html` in `main` (commit `dd9bcd7`).
- **2026-11-25 additional fix:** Found catalog desktop dealer button was 13px/12×14px while homepage uses 15px/15×20px; aligned catalog button sizing and navigation line-height/color in `catalog/index.html` (commit `16ddb448`).
- **2026-11-25 user verification:** User checked the published site and confirmed the header no longer shifts. Desktop homepage ↔ catalog header issue is resolved and approved. Mobile widths have not been separately confirmed.
- Previous issue: homepage «Главная»/logo navigation causing header disappearance; verify separately if it recurs.

## Working protocol for future chats
1. Read `PROJECT.md` and inspect the current repository tree and relevant files on `main`.
2. Compare requests with approved decisions and current code; do not rebuild pages from chat recollections.
3. Make minimal, targeted changes directly in `main` when requested.
4. Verify changed links/pages and report the commit SHA, files touched, and any unverified behavior.
5. Update this file when a design decision, structure, or task status changes.

## Technical optimization (2026-11-25)
- User approved cautious optimization to reduce giant HTML and chat context consumption while preserving approved design.
- Extracted six contiguous inline CSS blocks from `catalog/index.html` into `catalog/catalog.css` without changing CSS declarations or relative paths (commit `168826a`). Catalog HTML reduced from ~28.9K to ~14.2K characters. Live visual verification remains pending.
- Homepage `index.html` is ~2.54 MB and `products/HX40E.html` ~309 KB. GitHub `fetch_file` currently returns empty content for homepage; do not rewrite it without retrieving full verified bytes. Prioritize extracting embedded images into assets once safe full-file access is established.
- Avoid reintroducing header shifts; verify homepage/catalog transitions after stylesheet extraction.

- **2026-11-25 homepage optimization completed:** Main `index.html` reduced from 2,536,921 to 6,999 characters by extracting 10 embedded data-URI images to `assets/images/home-inline-01..10`, 13 inline CSS blocks to root `styles.css`, and inline JavaScript to root `script.js` (commit `265f2834dda4967be21954834c5d8c21d462c90f`). The original content and CSS rule order were retained; homepage references verified in repository. User visually verified the published optimized homepage on 2026-11-25 and confirmed everything looks correct. Do not rename extracted image files without updating references.

- **2026-11-25 user approval:** Optimized homepage visually checked and approved ("всё ок"). Next proposed phase: cautiously optimize `products/HX40E.html`, preserving approved product design; not yet started.

- **2026-11-25 HX40E optimization phase 1:** Extracted 18 inline style blocks into `products/hx40e.css` and inline tab JavaScript into `products/hx40e.js`, updated `products/HX40E.html` in `main` (HTML commit `a54cfba9`). HTML reduced ~305K to ~278K characters. Four embedded image data URIs remain; live visual/function verification pending. CSS relative paths preserved because stylesheet remains in `products/`.

- **2026-11-25 HX40E optimization phase 2:** User approved visual/function check after CSS/JS extraction. Extracted three base64 images to `assets/images/hx40e-inline-01.png`, `hx40e-inline-02.jpg`, `hx40e-inline-03.png`; updated `products/HX40E.html` to relative paths (commit `6a67d711`). HTML reduced to ~15.5K characters. User visual verification after image extraction pending.

- **2026-11-25 user verification:** HX40E page visually confirmed correct after image extraction, including product photo and header/footer logos. HX40E optimization is complete and approved. Next task awaiting selection.

- **2026-11-25 catalog adjustments:** CSS commit `4f62dab`: standardized fixed-mount radio image frames (GX1400/GX2410GPS/E/GX6000E) and visually reduced GX2410 by 12%; pointer cursor and keyboard focus indication only on functional linked cards (`data-href`, currently HX40E). Other cards remain non-clickable until their product pages exist. User visual verification pending.

- **2026-11-25 fixed-mount catalog follow-up:** User screenshots showed GX2410GPS/E still oversized and title lower despite initial CSS adjustments. Wrapped all three fixed model images in identical `.fixed-photo-frame` containers (HTML commit `505292a`, CSS commit `61931f3`), normalized fixed image height and margins, GX2410 scale .73 vs .90 others. Visual verification pending. Avoid changing header or portable cards.

- **2026-11-25 fixed catalog follow-up #2:** User screenshot still showed GX2410 title lower and radio larger. Removed GX2410-only `product-photo` class (commit `fb5ff0f`) and set fixed cards to explicit CSS grid rows for category, 245px image, title, description, remaining action (commit `71f7d34`). GX2410 scale .68, others .90. Await visual check; do not claim confirmed.

- **2026-11-25 CSS caching investigation:** User reported no visible change after fixed-card grid and GX2410 scale updates. Verified `catalog/index.html` contains the fixed-photo wrappers and GX2410 class removal. Added version query `catalog.css?v=20261125-5` in HTML to force refreshed stylesheet (commit `7b4a778`). Await user verification; caching is suspected, not proven.

- **2026-11-25 catalog copy:** User confirmed fixed-mount visual correction, then requested exact descriptions for GX1400, GX2410GPS/E and GX6000E. Updated three model descriptions in `catalog/index.html` (commit `48173a4`), retaining user wording. Published verification pending.

- **2026-11-25 HX40E accessories:** enlarged accessory cards to 3 columns desktop, 2 tablet, 1 narrow mobile; 225px image area. Added 13 manufacturer-hosted image references from standardhorizon.co.uk HX40E page (commits `128e149`, `847d3c0`). Hand strap and user manual remain placeholders. Images are currently external hotlinks, not yet copied to repository; MH-73 photo source is labeled MH-73 and should be confirmed as MH-73A4B before final approval.

## Approved mobile site header/footer — 2026-11-29
Shared `mobile-layout.css` linked on index.html, about.html, where-to-buy.html, dealer.html, contact.html, catalog/index.html, products/HX40E.html. On <=640px: 64px header, left 200px logo, right menu, dealer CTA within menu; footer descriptor hidden, logo full row, links in two columns with Contact before Information. Desktop styles unchanged. Future pages must include shared stylesheet and mobile dealer link in nav.

## Site-wide button palette — 2026-11-30
User approved using catalog orange #f36a10 for primary CTA buttons throughout the site, hover #d94f00. Implemented shared overrides in mobile-layout.css and refreshed stylesheet version in seven HTML pages (commit 3af7ab1 for CSS). Back-to-top remains separately approved adaptive white/blue outline. Live visual verification pending.


## Status update — 2026-12-01: banners, Bitrix24, Timeweb

- User approved homepage category banners. Left handheld banner is `HX891BT_navy.webp` (uploaded by user and referenced in `index.html`, commit `f932fc6`); right fixed banner remains unchanged. Do not replace either without approval.
- Bitrix24 portal: `compas-r.bitrix24.ru`. CRM form named `STANDARD HORIZON — Стать дилером` (form embed identifier `inline/11/5uffdi`); it was tested working, but user rejected embedded form's design and Bitrix24 branding. **Do not re-embed the Bitrix24 iframe/form.**
- User explicitly chose the original custom-styled dealer form. Restored in `dealer.html` (commit `d09bba4`), preserving its design. User confirmed to proceed with API integration.
- API implementation work: `bitrix-api/worker.js` is a Cloudflare Workers reference example only; `bitrix-api/README.md` documents it. `dealer-api.js` is a frontend client with **empty `DEALER_API_ENDPOINT`**, so submissions are deliberately disabled. `dealer.html` references `dealer-api.js` and requires comment (commit `41d78fe`). **No live CRM API integration is deployed or tested yet.**
- User chose **Timeweb Cloud** as API hosting instead of Cloudflare. **Existing server**, confirmed in Timeweb panel screenshot on 2026-12-01: `WEBHOSTCR`, public IP `92.255.76.79`, Ubuntu, 1 vCPU / 1 GB RAM / 15 GB NVMe, green running status. Do not propose creating another server without reason.
- Next: inspect existing server access/deployment method, adapt server-side handler for Timeweb (e.g. lightweight Node/Python service), configure HTTPS endpoint and reverse proxy, securely store Bitrix24 webhook secret on server, update `dealer-api.js` endpoint, test lead creation. Do not request secrets in chat or commit them to GitHub. Consider bot/rate protection and actual personal-data consent/privacy policy before enabling public intake.
- Important: current custom form uses combined contact field, while CRM form was configured with separate Name and Surname. API mapping needs verification. CRM source display label was `standardhorizon.ru`; API must use actual source ID. The CRM-form duplicate merging setting does not automatically apply to direct `crm.lead.add` API calls.
- User expects `PROJECT.md` to be maintained after significant changes and consulted at the start of new chats. Existing older sections may describe historical designs and are not necessarily the latest; deployed files on `main` remain authoritative.


## Status update — 2026-12-01 evening: Timeweb API, Nginx, UI

### Confirmed on Timeweb server (from terminal screenshots)
- Node.js API directory: `/opt/standardhorizon-api`; systemd unit `standardhorizon-api.service`, executing `/usr/bin/node /opt/standardhorizon-api/server.js` as `standardhorizon-api`, bound to `127.0.0.1:3000`.
- Environment files: `/etc/standardhorizon-api/bitrix.env` contains `BITRIX_WEBHOOK_URL` (secret; **never publish, paste into chat, or commit**). `/etc/standardhorizon-api/lead.env` was initially empty due to malformed shell paste, then populated successfully with `BITRIX_LEAD_TITLE="STANDARD HORIZON - Стать дилером"` and `BITRIX_SOURCE_ID=REPEAT_SALE`; permissions `600`, owned by root. The user added a systemd drop-in `override.conf` with `EnvironmentFile=/etc/standardhorizon-api/lead.env`; preexisting `env.conf` separately loads `bitrix.env`. Service restart showed `active (running)`.
- CRM field mapping checked: `TITLE`, `NAME`, `LAST_NAME`, `COMPANY_TITLE`, `SOURCE_ID`, `ADDRESS_CITY`, `COMMENTS`, `PHONE`, `EMAIL`. Actual source `REPEAT_SALE` corresponds to `standardhorizon.ru` in this Bitrix portal.
- Backup created: `/opt/standardhorizon-api/server.js.backup` (original ~573-byte health-only implementation). Current `server.js` replaced manually via nano with Node built-in HTTP server, GET `/health`, POST `/api/lead`; checks JSON content type, size ~16 KB, required `name,lastName,company,city,phone,email,comment`, email format; sends `crm.lead.add.json` using environment webhook and maps CRM fields. `node --check` passed. `systemctl status` showed service running and listening on 127.0.0.1:3000.
- Local tests confirmed: `curl http://127.0.0.1:3000/health` returned `{"status":"ok"}`; `POST /api/lead` with empty JSON returned `{"error":"All fields are required"}`. One curl immediately after restart failed to connect transiently, but subsequent status and tests succeeded. **No real lead has yet been created/tested**.
- Nginx active configuration found at `/etc/nginx/sites-enabled/default`. HTTPS `server` block with Certbot SSL settings and port 443 appears above ~line 65; HTTP block near lines 100–145 redirects to HTTPS. User was instructed to back up `default` to `default.backup` and opened it with nano; **no confirmation that proxy location was inserted, saved, tested, or reloaded**. Last position: user could not find `ssl_dhparam /etc/letsencrypt/ssl-dhparams.pem;` in nano; instructed to navigate near line 60 via Ctrl+_. User postponed to tomorrow.
- **Next step:** confirm editor state and backup, add an exact `location = /api/lead` inside HTTPS server (not HTTP), `proxy_pass http://127.0.0.1:3000/api/lead;`, allow POST only, then `sudo nginx -t`, and only on success `sudo systemctl reload nginx`. Test public endpoint with invalid JSON/empty fields, without creating CRM lead. Avoid exposing webhook.
- **Before public launch:** add server-side rate limiting / anti-bot controls and duplicate-submission protection; direct `crm.lead.add` does not inherit CRM form duplicate-merge setting. Verify site form's actual field names, ensure separate first/last name and required consent, then connect frontend `dealer-api.js` (currently endpoint empty) to `/api/lead`. Test a controlled real lead and confirm correct CRM fields. Reconcile any other site forms (e.g. documentation/contact) separately.
- **Potential implementation caveat:** the provided Node handler accumulates request body in a `for await` loop; oversized-body handling and other production protections should be hardened before exposing the endpoint publicly. Do not claim production readiness merely from local validation.

### Website UI changes in GitHub (2026-12-01)
- Homepage mobile category alignment CSS added; user still saw a thin strip at left of fixed banner. Follow-up mobile-only CSS cropped the left edge of `fixed-banner-final.webp` with `background-size:106% 100%` and right alignment (styles.css commit `fcfa920`, index.html cache update `e2169bc`). **User explicitly confirmed: “теперь ок”**. Keep approved banners and desktop appearance unchanged.
- Shared back-to-top button changed to transparent background, orange `#f36a10` outline and arrow on desktop/mobile, 44px desktop / 40px mobile; follow-up made border solid 2px, increased arrow stroke to 2.8 and removed soft shadows (back-to-top.css commit `8dacee9` plus cache-busting updates on main/catalog/about/where-to-buy/dealer). Other pages using the shared stylesheet may still need cache-busting.
- Added minimal solid orange square SVG favicon at root `favicon.svg` (commit `f61a372`) and linked from `index.html`, `catalog/index.html`, `about.html`, `where-to-buy.html`, `dealer.html`. Check remaining product/contact pages for consistent favicon as needed.
- Site currently accessible at `https://standardhorizon.ru/`. GitHub commits do not by themselves prove Timeweb deployed assets are synced; verify live deployment when relevant.

### Continuation protocol
Resume **Nginx HTTPS reverse-proxy step** first, one terminal command or edit at a time, with screenshots as the user prefers. Do not repeat completed API setup or ask for the webhook secret.


## Status update — 2026-12-05: Nginx public endpoint and dealer form code
- On Timeweb, user added `location = /api/lead` inside the HTTPS Nginx server, proxying POST to `http://127.0.0.1:3000/api/lead`. Initial `nginx -t` failed because backup `/etc/nginx/sites-enabled/default.backup` was loaded as a duplicate site; moved to `/root/nginx-default.backup`. Retest passed, `sudo systemctl reload nginx` succeeded.
- Public POST `https://standardhorizon.ru/api/lead` with `{}` returned HTTP 400 and `{"error":"All fields are required"}`, proving Nginx → Node routing. **Real CRM lead creation is still untested.**
- Inspected current GitHub `dealer.html` and `dealer-api.js`: form had combined `contact`, `region`, and empty API endpoint, JS checked `result.ok` instead of server `result.success`.
- Updated `dealer.html` (commit `3a4257b`) to separate required `name`, `lastName`, `city`, preserve original styling, clarify required comment, bump JS version. Updated `dealer-api.js` (commit `96c3d9c`) to POST seven fields to same-origin `/api/lead`, validate consent, ignore honeypot, block double submits while pending, expect `success:true`, display status and reset on success.
- **Deployment not verified**: GitHub changes do not necessarily synchronize with Timeweb. Check live `dealer.html` and `dealer-api.js` versions and deploy carefully before a controlled real lead test.
- **Not production-ready until** privacy-policy placeholder replaced with actual policy and legally appropriate consent, server-side anti-spam/rate limiting and duplicate mitigation implemented, and end-to-end CRM test confirmed. Client-only honeypot and disabled button are not server-side protections.


## Status update — 2026-12-07: Bitrix24 integration working; CRM architecture agreed

**This section supersedes earlier pending/unverified integration notes above.** User confirmed end-to-end live submission of the «Стать дилером» form at https://standardhorizon.ru and verified lead fields in Bitrix24 on 2026-12-07.

### Production API and form
- Timeweb Cloud: `/opt/standardhorizon-api/server.js`, Node.js 22, systemd `standardhorizon-api.service`, local `127.0.0.1:3000`. Nginx HTTPS `/api/lead` proxies to the Node API.
- Bitrix webhook is held securely in `/etc/standardhorizon-api/bitrix.env` as `BITRIX_WEBHOOK_URL`. **Never expose or commit the secret.**
- Dealer form required fields: name, lastName, company, city, phone, email, comment. Backend validates them and calls Bitrix24 `crm.lead.add.json`.
- CRM lead title: `STANDARD HORIZON - Стать дилером`. CRM source shown as `standardhorizon.ru` (current source ID configuration uses `REPEAT_SALE`).
- Custom city field: `UF_CRM_1784115028279: city`; replaced earlier `ADDRESS_CITY` because user wants separate field «Город». Confirmed in CRM.
- Custom lead field **«Тип обращения»**: `UF_CRM_1796670588` (single-select, **mandatory**, visible in filter and list). Values from `crm.lead.fields.json`:
  - `863` — Заявка на дилерство
  - `864` — Потенциальный клиент
  - `865` — Коммерческий запрос
  - `866` — Другое
- Server code now includes `UF_CRM_1796670588: 863,` immediately after city mapping. User edited via Timeweb nano, verified syntax, restarted service, got `{"status":"ok"}` and **confirmed that the new test lead received the correct type**.
- Server protects against duplicate phone+email submissions in a 10-minute window using an in-memory map. Nginx request rate limit was set to 30/hour with burst 2; recheck current config before changing it.
- Commands for health/check: `node --check /opt/standardhorizon-api/server.js && sudo systemctl restart standardhorizon-api && sleep 2 && curl -sS http://127.0.0.1:3000/health`.
- Timeweb browser console captures Ctrl+W (closes browser tab), so avoid nano Ctrl+W search. Use `sudo nano +116 /opt/standardhorizon-api/server.js` to jump near fields (line may shift).

### CRM model agreed
- КОМПАС-Р is a **distributor serving dealers**, not end customers. Leads exist to qualify prospective dealers.
- Existing lead stages remain unchanged: Новый лид → В дозвон → В работе → Качественный лид / Некачественный лид. A qualified lead is converted to the client database; an unqualified one is not.
- «Тип обращения» classifies lead purpose. **«Источник» is separate**: website, exhibition, cold call, recommendation, etc. Exhibition and cold calling are *not* lead types.
- For manual entry, managers select one of the four mandatory lead types and the source. Website dealer form automatically sets type 863.
- Commercial requests from **existing dealers** belong with the existing company/order/deal, not a new lead.
- Proposed separate Bitrix24 **smart process «Обращения»**, not yet implemented, for technical consultations, documentation, service/warranty, product information, where-to-buy requests and other noncommercial inquiries.
- Proposed process stages: Новое → В работе → Ожидаем ответ → Закрыто. Requests should be recorded even for unknown companies without adding them to the client database. For existing dealers link the request to their company. If a request reveals potential dealership interest, create a **separate lead** from the request (robot or REST API, implementation to be decided).
- Do not claim smart process, conversion automation, or additional site form integration is already deployed. Confirm Bitrix24 tariff and permissions.

### Next tasks and project separation
1. Keep **Standard Horizon** project for website/catalog/UX and form-to-CRM integration.
2. Create separate ChatGPT project **«КОМПАС-Р | CRM и автоматизация»** for Bitrix24 configuration, smart process «Обращения», dealer qualification, CRM analytics, and 1С:УТ integration.
3. Build «Обращения» in Bitrix24, define fields/stages/owners and lead-creation workflow.
4. Only then connect site technical/documentation forms to this smart process.
5. For each new chat read this file, verify live code and deployment; avoid repeating completed work.

**Security:** repository contains no webhook URLs, tokens, passwords or personal data of test leads.


## Status update — 2026-12-18: Three contact form variants visually confirmed

The user provided **three screenshots of the live Standard Horizon contact page** (`contact.html`), each with a different value selected in the same **«Тема обращения»** dropdown. These are **three states of one form**, not three separate forms.

### 1. «Поиск дилера в регионе» (topic = `dealer`)
- Visible fields: «Тема обращения» (required), «Ваше имя» (required), «Электронная почта» (required), «Телефон» (optional), «Город / регион» (required), «Сообщение» (required), consent checkbox, «Отправить сообщение».
- «Модель радиостанции» is hidden and disabled.
- Screenshot confirms layout: two-column pairs for topic/name and email/phone, full-width region and message, orange submit button.

### 2. «Запрос технической документации» (topic = `documentation`)
- Same fields as above, plus **«Модель радиостанции» (required)** between contact details and region.
- The model is prefilled with `HX40E` when coming from the HX40E product page using query parameter `model=HX40E`.
- Screenshot confirms the extra field appears and the same visual design is maintained.

### 3. «Другой вопрос» (topic = `other`)
- Same visible fields as «Поиск дилера в регионе»: topic, name, email, optional phone, required region, required message, consent checkbox, submit button.
- Model field hidden and disabled.
- The first screenshot showed the dropdown open with all three options and the «Другой вопрос» entry; user explicitly confirmed this is the third topic.

### Source-code confirmation
GitHub `contact.html` (main) was inspected 2026-12-18. It contains exactly one form with `id="contact-form"`, the three topic values `dealer`, `documentation`, `other`; email is required. `updateModelField()` toggles model field visibility, disabled state and required status based on `topic === 'documentation'`. Query parameters `topic` and `model` support preselection.
**Important:** submit handler currently only displays «Отправка формы пока не подключена. Данные не переданы и не сохранены. Напишите нам на marketing@compas-r.ru.» No actual API submission is wired. Do not claim these forms already send data to Bitrix24.

### Approved and next steps
- The user provided screenshots for all three variants; the assistant recommended keeping the current visual layout and field behavior unchanged.
- Intended destination: **separate Bitrix24 smart process «Обращения»**, preserving the selected topic in a dedicated field, **not CRM leads**. This smart process has **not yet been created**.
- Next: create and configure «Обращения» in Bitrix24 (fields, stages, responsible users); then add a secure server endpoint in Timeweb and connect `contact.html` submit handler, test all three topics end to end.
- Existing «Стать дилером» form and working `/api/lead` integration should not be modified.

## Status update — 2026-12-18: Unified site header across all pages

- User reported visual differences in top navigation on catalog and product pages versus the rest of the site.
- Inspected seven HTML pages in `main`: catalog and HX40E used independent CSS with a 250px header logo versus the approved homepage's 285px logo; all pages used consistent mobile-layout.css.
- Added shared `site-header.css`, loaded after existing stylesheets on all seven pages. It establishes the same logo dimensions, desktop navigation typography and gaps, and orange dealer CTA, while retaining approved mobile menu behavior.
- Replaced catalog's embedded base64 header logo and HX40E's duplicate header-logo path with `../assets/images/home-inline-02.png`, identical to the existing home image (verified binary equality for catalog base64).
- No product layouts, imagery, form processing or footer styles were changed.
- Code consistency checked; published desktop/mobile visual verification by the user is still pending.


## 2026-12-19: Directus CMS integration, phase 1
- User confirmed Directus is the content management system; GitHub remains for site development/design.
- Directus 11.17.4 at https://cms.standardhorizon.ru; Products collection has 9 models. Public Policy grants read only for published records with selected public fields; anonymous API verified: draft-only returned empty data, publishing HX40E returned one published product.
- Added catalog/catalog-directus.js and linked it from catalog/index.html. Progressive enhancement updates the **description** of matching existing cards from published Directus records. Original nine HTML cards and approved design remain intact; no model disappears while draft. API failure, timeout or CORS block preserves static content.
- **Not yet verified live:** browser CORS, Timeweb deployment, whether changing HX40E description in CMS updates the live catalog. Check this with user before expanding CMS-controlled fields.
- Future: fully CMS-driven catalog and product detail content, media uploads, homepage/other pages, editor roles. Do not remove static fallback until all nine records are published and complete. Never put API tokens in frontend.


## 2026-12-19: HX40E CMS detail content
- Public API confirmed by user to return published HX40E with populated `body` HTML and 15-line `specifications` text.
- `products/hx40e.js` progressively loads those two fields on HX40E detail page; original static description and specifications remain as fallback on API failure. Existing tabs, hero, accessory cards and images are unchanged. Table rows are created with textContent, splitting each line at its first colon. Live visual/CORS verification pending.


## 2026-12-19: HX40E accessories fully integrated and verified
- Directus collection `product_accessories` created with fields `product` (relation to `products`), `name`, `description`, `image` (Directus file), `category` (`included` / `optional`), `sort`, `status`.
- HX40E has `products.id=1`; 14 accessory records imported and published (7 included, 7 optional). All 14 source images uploaded to Directus and linked successfully.
- Reusable import scripts: `scripts/import-hx40e-accessories.sql` and `scripts/upload-hx40e-images.py`; image uploader prompts locally for Directus credentials, no credentials committed.
- `products/hx40e.js` now fetches `product_accessories` and renders cards in the approved two-grid layout; static markup remains fallback on failed requests. Final JS commit `f6c61b3568cb496683464ccf80e2d40e1ee17618` removes redundant `status` query filter.
- Debugging: HTTP 403 was caused by missing `product_accessories` read permission in Directus **Public Policy**, not CORS. User configured custom Read permission with item filter `status = published`; Create/Update/Delete remain disabled. Live site then successfully reflected edited CAT460 description from CMS, confirming end-to-end operation.
- User subsequently restored CAT460 description to `Гибкая антенна`.
- Next proposed model: HX210E. Reuse CMS collection and frontend rendering pattern; do not assume its accessories or content are already populated.
