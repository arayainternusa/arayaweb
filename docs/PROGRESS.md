# Progress and release record

## Indonesian NORIS distributor wording — 18 November 2026

Commit `b0d1115` uses “Distributor Resmi NORIS di Indonesia” as the Indonesian page heading and title. The opening sentence records the sole authorised appointment in the owner's approved wording. The homepage link matches the new title. Checked the desktop and mobile preview, then verified the live page title, heading, opening sentence, canonical address, and homepage link over HTTPS. [Production run](https://github.com/arayainternusa/arayaweb/actions/runs/44296877477)

## Distinct layanan hero photos — 16 November 2026

Commit `dedafed` replaced eight repeated hero photos on Perbaikan Kapal with distinct archive photos, including the approved KM Binaiya autopilot and KM Awu electrical-panel shots at A3 and A7. The [photo workflow](WORK-PHOTOS-2026-10-14.md#layanan-hero-photo-workflow) records how to prepare, order, and verify the lineup. Browser checks covered the selected slides on desktop and mobile. The live HTTPS check confirmed 40 distinct photos across the six photo heroes and matched all eight new WebP files to the release. [Production run](https://github.com/arayainternusa/arayaweb/actions/runs/43883928395)

## Service hero photo release — 16 November 2026

Commit `77924e9` updated the service hero lineups. Live slide counts are 10 for Perbaikan Kapal, 7 for Kelistrikan, 6 for Mesin, 7 for Otomasi & Monitoring, 6 for Kemudi & Manuver, and 4 for Fire Alarm. The Crane hero is text-only. Desktop and mobile Fire Alarm captures are in the workspace `artifacts` folder.

The GitHub Actions build and Rumahweb deployment succeeded. The post-deployment check confirmed the exact slide order on all seven service pages and matched all 17 new WebP files over HTTPS. [Production run](https://github.com/arayainternusa/arayaweb/actions/runs/43847194497)

## Navigation, steering, controls and genset keyword research — 4 November 2026

Owner expanded the research to navigasi/kontrol/genset and kemudi kapal. Added 27 Indonesian candidates to the existing research plan, now 55 keywords. Surabaya + Gresik / Google / Oct 2025–Sep 2026: twelve additions show 10–100 monthly ranges, including navigation, steering, genset/generator, sistem kontrol, alarms and panels; fifteen narrower/control/retrofit terms have unreported volume. Checked all additions against rendered rows and the downloaded CSV. Joint eight-term East Java Trends data was downloaded and analysed with partial week excluded: only two complete weeks have positive interest, so no reliable city-level winner. Genset/panel Planner ranges coexist with zero Trends indices; do not treat the latter as no demand. Sampled primary educational/manufacturer search results confirm mixed intent risks. [Full findings and sources](SHIP-SYSTEM-KEYWORDS-2026-11-04.md). Research plan only; active ad package, campaign settings, website and budget unchanged; no launch or Git push.

## Four Indonesian ship terms compared in Google Trends — 4 November 2026

Compared perbaikan kapal, perawatan kapal, servis kapal and retrofit kapal jointly under East Java / Past year / All Categories / Web Search. Downloaded and checked 53 weekly rows; excluded the incomplete week beginning 1 November, leaving 52 complete weeks. Only two complete weeks show positive interest for perbaikan/perawatan (49/50 then 100/85); servis/retrofit are zero throughout, which does not establish zero demand. No Surabaya/Gresik regional breakdown is available in this report. The UI's 5-versus-3 average is distorted by the partial week; no strong local winner is claimed. Propose perbaikan/perawatan as main system-service wording, retrofit as a supporting specialist offer. Full findings, calculations, source and limits: [comparison](SHIP-KEYWORD-COMPARISON-2026-11-04.md). No copy, website, web campaign or budget changes and no launch. Evidence retained privately in .qa.

## Indonesian-only ad preparation — 4 November 2026

Owner chose Indonesian-only advertising after the keyword research. Updated the generator to exclude English ad variants and English positive-keyword candidates, retaining technical terms and exclusion negatives. Generated three paused Indonesian ads, three Indonesian group names and twenty-four paused Exact/Phrase keyword rows. Updated Indonesian copy to Perawatan/Servis, retained perbaikan/upgrade/retrofit and validated character limits. English source variants remain historical references, not import rows. Regional estimates come from the owner's Google Ads Keyword Planner research plan (Surabaya + Gresik, Google, all languages, October 2025–September 2026), not Analytics visitor queries. No web campaign edit or launch, website change, Git push or deployment.

## Search wording checked against Google data — 4 November 2026

Inspected live GA4 (last seven days: 9 organic sessions, 3 Surabaya active users; not joined), confirmed no Search Console link and no accessible site property in the signed-in Search Console account. Query-by-city is not supported by the GA4 Search Console query report. Reopened and extended the saved Surabaya/Gresik Keyword Planner research plan to 28 terms, verified Google/all-languages/Oct 2025–Sep 2026 scope, downloaded historical metrics and preserved the original export and screenshot privately. Both Indonesian and English broad repair/maintenance terms show 10–100 monthly ranges; ship retrofit also 10–100, retrofit kapal/narrow technical terms mostly unreported. Data does not establish an Indonesian-first advantage. Full observed rows, sources, interpretation and limitations: [Search-term evidence](SEARCH-TERM-EVIDENCE-2026-11-04.md). Research-plan changes only; no campaign edit or launch, website deployment or Git push.

## Marine maintenance, repair and retrofit copy — 4 November 2026

Owner clarified all three marine ad groups must offer maintenance, repair, upgrades and system retrofits. Revised all six Indonesian/English ads, including explicit service descriptions and relevant headlines. Added six system-specific retrofit/upgrade terms in Exact/Phrase forms, increasing the local keyword package from thirty to forty-two rows. Regenerated CSV/JSON using prepare_ship_ads.py; all headlines/descriptions fit the existing 30/90 character limits, and positive rows remain Paused. Corrected stale package approval wording to reflect the approved Rp100,000 total/seven-day test while retaining no launch approval. Saved source copy and package notes. Local only; no web draft edit, Git push, deployment or launch.

## Ads status verified — 4 November 2026

Google Ads Campaigns screen shows no enabled campaigns and one saved Search draft, `ARAYA | Ship Services | Surabaya-Gresik | DRAFT`. Local package rechecked: three groups, six ads, thirty Exact/Phrase keyword rows and ten negatives. The full package still needs upload/review; the last detailed web draft inspection had only the electrical group/Indonesian ad. Owner budget remains Rp100,000 total over seven days; provisional 28 October–3 November dates are expired and must be reset before launch. Live homepage, all three landing anchors and installed measurement runtime checked. Current Ads conversion mapping/link status still requires verification. No campaign edit/launch or Git push. [Detailed current status](ADS-PROGRESS-2026-11-04.md).

## Rp100,000 total first-test budget — 27 October 2026

Owner selected Rp100,000 total and seven days. Changed the unlaunched Search draft from average daily to Campaign total budget, entered 100,000 and provisional 28 October–3 November dates. Dates must be reset to actual approved launch window before publishing. This supersedes Rp25,000/day and all earlier suggestions. Campaign-total mode supports an overall campaign-cost ceiling; pacing can vary. No Publish action. Latest details recorded in the ads package README.

## Lower ship-ad draft budget — 27 October 2026

Owner requested lower spending than Google's automatic IDR243,987/day suggestion. Selected IDR25,000/day for the saved construction draft ([ID removed]); this amount is the agent's choice in response to the request, not an exact amount supplied by the owner. UI confirms 25,000 and updates estimated weekly cost to about IDR175,035, average CPC IDR15,912; these are volatile model forecasts, not actual charges or guaranteed performance. Per-click limit and total test exposure remain undecided. Standing no-launch instruction remains; no campaign published.

## Ship-service campaign preparation — 27 October 2026

Prepared the [complete three-group content package](ads/ship-services-2026-10-27/README.md): six Indonesian/English responsive ads, thirty exact/phrase keyword entries, ten negative-phrase candidates and three paused group rows. Generator validates characters/counts. Created and exited a saved Google Ads Search construction draft ([ID removed]), verified account still shows zero campaigns. Regional Presence settings and Search-only exclusions saved. Web draft currently holds one electrical group/Indonesian ad; complete three-group package remains local, not uploaded. Mandatory Contact goal selection auto-created an unverified Website conversion [ID removed]; changed to Secondary and verified persistence. No new measurement tag installed. Google-restored IDR243,987 draft budget is explicitly unapproved. Full settings, limitations and remaining steps documented in package README. No launch, Git push or website deployment in this ads-preparation turn.

## Navigation/motion fixes deployed — 27 October 2026

Owner authorised all reviewed fixes. Source 2ce7cccefdf777b6b73e8f562c3013a8fdbadcd1 passed main CI [40431823160](https://github.com/hakiimm8/arayaweb/actions/runs/40431823160) and automatic production [40431888641](https://github.com/hakiimm8/arayaweb/actions/runs/40431888641). Independent live HTTP checks confirm hero eyebrow removed and CSS/JS match local checked files (normalising line endings). This publishes navigation offsets, Home no-reload behaviour, slower entrances, hero-label removal and clean mobile sticky header. No ads launched. Release note is committed in docs/NAVIGATION-MOTION-RELEASE-2026-10-27.md.

## Mobile contact-strip clipping — 27 October 2026

The longer WhatsApp utility text wrapped on narrow screens while the sticky header retained a fixed negative top offset, leaving a clipped contact line above the logo. Hide the utility strip at widths up to 680px and set the mobile sticky top to zero. Footer WhatsApp and main contact CTA remain available. Regenerated local preview and passed static validation. Not deployed.

## Remove duplicate hero company label — 27 October 2026

Removed the homepage hero eyebrow “PT ARAYA INTERNUSA” and its decorative line at the owner's request. Navbar logo and main service heading remain. Regenerated the local preview; static validation passes. Local only, not deployed.

## Navigation alignment and calmer motion — 27 October 2026 (local preview)

Owner reported excessive spacing at anchor destinations, Home reload glitch and fast hero text. Anchor scroll padding now uses settled sticky-header height; main section scroll margins account for existing section padding to place introductory text about 44px below the header. Same-page Home/logo clicks scroll to zero without reload; modified clicks and cross-page navigation remain native. Hero/brand text entrances slowed from 280ms to 950ms, other text to 600ms, shared interaction transitions to 280ms and disclosure entrances to 350–450ms. Reduced-motion behaviour preserved.

Desktop browser at 1440×900 verified About/Clients text positions around 134px against 91px header bottom and correct active links; Home reaches scrollY 0 with empty hash and Home active. Mobile 390×844 Services text at 131px against 88px header, menu closed, correct Services selection and no horizontal overflow. Viewport reset. Static checks, existing navigation tests, six experience tests, JS syntax and new Home no-reload regression test pass. Added the new test to main-push CI; no PR triggers added. Not committed or deployed; local preview remains open.

## Office/contact update deployed — 27 October 2026

Published source cb140da6d80ad2fb4ae0dc05994e7bfc628ee6f6. Main CI/Pages [40429774985](https://github.com/hakiimm8/arayaweb/actions/runs/40429774985) and automatic production [40429818091](https://github.com/hakiimm8/arayaweb/actions/runs/40429818091) succeeded. Independent HTTPS check confirms exact office header, nationwide marine-service sentence, removal of old number/hours and production measurement marker. Before deployment, live measurement runtime matched local and published GTM contained the expected GA4 ID/contact event. No Ads launch. Research drafts remain uncommitted locally; deployed release includes its own office/contact release note.

## Header office label — 27 October 2026

Changed the shared utility header to the owner's exact wording, “Surabaya & Jakarta Offices”. Nationwide service coverage remains in the service copy and metadata. Regenerated local pages and passed static validation. Not pushed or deployed.

## WhatsApp as the site contact number — 27 October 2026

Owner requested WhatsApp for all numbers. Replaced the shared utility landline with WhatsApp +62 813 2639 6262, removed the redundant footer landline (retaining its existing WhatsApp link), and updated Organization telephone to +6281326396262. Updated privacy copy to reflect WhatsApp/email links. Existing contact-location tracking attributes remain. Regenerated all local pages; static validation and six experience tests pass; no old landline or tel: links remain in generated HTML. Local only, not pushed or deployed.

## Remove published business hours — 27 October 2026

Removed Mon–Sat opening hours from the shared header, footer and Organization openingHoursSpecification at the owner's request. Regenerated all local pages; static validation passes and generated HTML contains no previous hours. No replacement availability or 24/7 claim added. Local preview only; not pushed or deployed.

## Nationwide ship services and office wording — 27 October 2026

Owner clarified repair coverage is nationwide, with offices described as Surabaya and Jakarta. Updated local marine introduction, homepage meta/Open Graph description, marine Service schema description, About text, shared utility header and office labels. Retained the precise Taman, Sidoarjo street address and map destination; organization schema names the Surabaya office while preserving its Sidoarjo postal locality. Nationwide areaServed is unchanged. Regenerated preview HTML. Static validator, six experience checks, JS syntax and diff whitespace checks pass. Local browser at http://127.0.0.1:8774/#marine-services visibly confirms the full new sentence in the narrow layout without clipping. No push or production deployment; preview is open for owner review.

## Three ship-service ad groups and copy — 26 October 2026

Owner approved electrical/automation, alarms/monitoring, and engine/generator controls as three groups within one Surabaya–Gresik Search campaign. Prepared [six local ad drafts](SHIP-SERVICE-AD-COPY-2026-10-26.md): Indonesian and English variants for each group, 48 headlines and 18 descriptions, all within Google's 30/90-character limits. Added keyword candidates, cautious phrase-negative proposals and relevant existing marine anchors. Recorded the earlier saved Keyword Planner research plan and sparse forecast limitations in the [regional plan](SURABAYA-GRESIK-MARINE-SEARCH-2026-10-26.md). Copy is not uploaded; budget and launch remain unapproved. No website changes, Git push, deployment or campaign launch in this continuation.

## Initial ship-service advertising area — 26 October 2026

Owner selected Surabaya and Gresik because proximity to the office makes prospect visits, new clients and order fulfilment more practical. Updated the master Ads plan to make this commercial ship-service focus authoritative over the historical industrial-first proposal. Saved [regional working plan](SURABAYA-GRESIK-MARINE-SEARCH-2026-10-26.md) and [nationwide public-AIS insights](INDONESIA-AIS-INSIGHTS-2026-10-26.md). Budget/bids and launch remain unapproved; the old Rp100,000/day is a proposal only. Local documentation changes only: no Ads configuration, campaign launch, Git push or deployment.

## Short generic service descriptions — 15 October 2026

Owner requested concise generic copy across every service. Replaced all 32 scope paragraphs (12 marine, 8 industrial, 12 automation/electrical) with one sentence each, 9–14 words, removing extended assessment/process explanations and model examples. All headings, IDs, service coverage and category structure remain. This supersedes the earlier SEO paragraph expansion. Desktop and 390px browser review confirms shorter copy and no horizontal overflow; screenshots saved privately under `arayaweb/docs/evidence/short-service-copy-20261015/`. Static validator, experience (6), hierarchy (4), production (5) checks and JS syntax pass. Source [eabf04e](https://github.com/hakiimm8/arayaweb/commit/eabf04e219b61b3aef319a996166b56bc3d67bc6) passed [CI/Pages 38673210472](https://github.com/hakiimm8/arayaweb/actions/runs/38673210472) and [automatic production 38673250619](https://github.com/hakiimm8/arayaweb/actions/runs/38673250619). Published browser verifies all 32 paragraphs are one sentence, 9–14 words, and confirms concise copy in all three categories with no mobile overflow. Later documentation-only pushes follow normal CI/CD; these links record the verified functional release.

## Mobile client logos slide left — 15 October 2026

Owner confirmed the client-logo strip should animate on mobile like desktop. Extended the existing CSS-only marquee to mobile with 48px spacing and a 30-second continuous leftward loop. Desktop remains 38 seconds/72px; reduced-motion mode retains a readable grid and one accessible logo list. Browser checks at 390px, 355px and 1280px confirm moving transforms, equal contiguous track widths and no horizontal document overflow. Screenshots and measurements saved privately; viewport reset. [Implementation and evidence](MOBILE-CLIENT-LOGOS-2026-10-15.md). Source [b73fb8c](https://github.com/hakiimm8/arayaweb/commit/b73fb8ca13749f03801efcdaac5a2f0ec9d615d4) passed [CI/Pages 38669115057](https://github.com/hakiimm8/arayaweb/actions/runs/38669115057) and [automatic production 38669162639](https://github.com/hakiimm8/arayaweb/actions/runs/38669162639). Live mobile browser confirms the new stylesheet, both animated tracks, 30-second duration and no page overflow. Later documentation-only pushes follow the normal pipeline; these links record the verified functional release.

## Static production launch and automatic deployment — 15 October 2026

Owner authorised the root-domain static launch, no website database/company-profile download and deployment after successful main pushes. Fresh file/database backups passed server integrity checks and local matching SHA-256 verification; database has 62 tables. Implemented immutable releases outside the web root, stable public aliases, managed HTTPS/legacy routing, main-only automatic promotion of the checked CI package, exact public file checks and guarded rollback. Hosting probes and private activation/rollback fixtures pass; independent critical review findings on routing-write recovery were fixed. No PR workflow triggers or environment protection changes. [Launch design, operational instructions and validation](PRODUCTION-LAUNCH-2026-10-15.md).

Initial source `656d4e0` passed CI 38663695623. Production run 38663747721 failed its legacy-URL gate and automatically restored the original WordPress site; SSH confirmed the original entry point and directory. Correction privately retains the old WordPress directory during first activation, with directory restoration included in initial rollback; actual hosting fixture passed. Corrected launch pending.

Corrected source `2fb94b9` passed CI 38664296509. Independent HTTPS verification passes all 75 exact file hashes, metadata/indexing, redirects, retired downloads and protected URLs. Production run 38664332138 still uses an overly strict 404-only check for `/.git/config`, which the provider safely blocks with 403. Updated the gate to accept either protected status and added a refusal/acceptance regression test; the final workflow launch remains pending.

**Launch completed:** [2d59720](https://github.com/hakiimm8/arayaweb/commit/2d5972009badeeb3ff9bbf9eefc01bca6b182472) passed [main CI 38664775890](https://github.com/hakiimm8/arayaweb/actions/runs/38664775890) and [automatic production 38664814402](https://github.com/hakiimm8/arayaweb/actions/runs/38664814402). The root domain now serves the new static website. All 75 public hashes and indexing/redirect/retirement/protected-path gates pass. SSH confirms active pointer, matching package hashes and private WordPress restoration copy. Browser verifies clean root, both brand pages, loaded hero images, mobile service/contact navigation, active Services and header clearance without horizontal overflow. Screenshots/evidence saved privately. Preview remains noindex; database, DNS and email are unchanged. Future main pushes run the same CI/CD automatically; the Actions summary records the latest release, including subsequent documentation-only pushes.

## Authorised-distributor wording and SEO improvements — 15 October 2026

Owner selected authorised distributor and approved the other SEO improvements. Updated homepage/brand metadata, visible distributor propositions and per-brand relationship data. Expanded all 30 existing scope descriptions and added owner-mentioned water-level/cargo monitoring (32 scopes total), with explicit AMS, overhaul, steering and generator-control coverage. Preserved design, native disclosures, all prior anchors, brand product/application counts and leadership-before-contact order. Company schema uses the sharp original emblem and relevant service topics; visible FAQs remain with retired FAQPage markup removed. Prepared a 65-URL migration CSV with ten equivalent-content targets and 55 pages marked for review. Local validation and desktop/mobile checks pass. [Implementation, verification and remaining inputs](SEO-IMPROVEMENTS-2026-10-15.md). Production unchanged.

Release [7fed5f5](https://github.com/hakiimm8/arayaweb/commit/7fed5f5160b347a6b6b1e3b5636945d36f261902) is on main; [Actions/Pages run 38642435349](https://github.com/hakiimm8/arayaweb/actions/runs/38642435349) succeeded. Published Home, Noris, ComAp and sitemap source match the release after normalising line endings. Browser confirms the ComAp authorised-distributor introduction, updated title, intentional noindex and no horizontal overflow at 390px mobile. Published screenshots are saved in the SEO improvements evidence folder.

## SEO analysis — 14 October 2026

Reviewed the published new homepage/Noris/ComAp pages, source and freshly built production candidate, current WordPress homepage, manufacturer partner/contact sources and current Google guidance. Documented technical, metadata, content, images, local identity, migration and commercial-intent findings, manual readiness ratings and keyword themes for all 30 scopes. Confirmed intentional preview noindex; new design is not live at the company domain. Manufacturer sources checked do not independently establish Araya's current authorised appointment; absence is not evidence of non-authorisation. PageSpeed API returned 429, so no new performance score is asserted. [Full audit and recommendations](SEO-REVIEW-2026-10-14.md). Raw evidence retained privately; no website/hosting changes.

## Leadership placement — 14 October 2026

Owner requested Leadership & management immediately before Get in Touch. Moved the existing three-portrait section after Brand Partners & Equipment, as the final homepage section before Contact. Names, roles, portrait styling and service content remain as verified. Source/build order checks and preview validation pass. Release [d6235ea](https://github.com/hakiimm8/arayaweb/commit/d6235ea55cc47da45480dd9dc3d75008eb426484) deployed successfully in [Pages run 38592995060](https://github.com/hakiimm8/arayaweb/actions/runs/38592995060), after a deployment delay. Published homepage matches the release and browser confirms leadership is the final main section immediately before Contact. Screenshot saved in the existing leadership evidence folder. Production unchanged.

## Leadership section and service-photo correction — 14 October 2026

Owner requested smaller, better-proportioned service photos, more visual depth, removal of Araya at Work and a dedicated director/managers section. Reduced photos to 32% of the inset service row with restrained height, added orange rules/subtle shadows, removed the work gallery and added three original portrait cards between About and Services. Names/roles match the owner reference. All scopes, bookmarks and final contact actions remain. Desktop/mobile/narrow-mobile checks and local validation pass. [Sources, assets, decisions and evidence](LEADERSHIP-AND-SERVICE-BALANCE-2026-10-14.md). Release [f8f68f8](https://github.com/hakiimm8/arayaweb/commit/f8f68f8baf465c61b6b6849b390335f0bc085a49) is on main. [Actions/Pages 38591766605](https://github.com/hakiimm8/arayaweb/actions/runs/38591766605) succeeded. Published browser confirms three loaded leadership cards, 260px desktop service-photo height and no work gallery. Homepage/style match after normalising line endings; all six portrait assets match byte-for-byte. Production unchanged.

## Photo-led landing page — 14 October 2026

Owner requested larger service photographs and more pictures than text on the landing page. Services now have large visible pictures and brief introductions, with all 30 scope descriptions retained in collapsed native disclosures. Added the two owner-supplied engine-room/switchboard photographs in matching orange-accented cards. Responsive WebP variants total about 102KB for the two smaller candidates, with lazy loading. Desktop, 390px and 355px browser checks confirm contained layouts, loaded pictures, keyboard disclosure and preserved deep links. Local validation and regression checks pass. [Sources, asset sizes, layout and evidence](WORK-PHOTOS-2026-10-14.md). Release [c7c4095](https://github.com/hakiimm8/arayaweb/commit/c7c40952c25536a969d150b5ff27a63e4178d51d) is on main. [Actions/Pages run 38585027614](https://github.com/hakiimm8/arayaweb/actions/runs/38585027614) succeeded. Published browser check confirms three photo-led service features and two work-photo cards. Homepage/style contents match after normalising Windows/Linux line endings; all four published WebP files match byte-for-byte. Production unchanged.

## Hierarchy, mobile and navbar fixes — 14 October 2026

Owner approved implementation of the complete review. Consolidated service entry layers into three photo-illustrated disclosures, retained all 30 scopes/legacy anchors, added semantic headings and consistent chevrons, and moved About's title before its photo. Brand profiles now precede Contents; Applications/Products headings are direct, Noris group/product levels are distinct, explanations precede diagrams and equipment briefs are compact. Mobile logo grid is regular; header stays in one row and its measured offset is independent of page-index. Navbar tracks current section, page-end Contact and current/future brand identity. Local regression suite and desktop/mobile/narrow-mobile browser checks pass. Independent review findings fixed and covered by tests; no deferred findings. [Implementation, checks and evidence](HIERARCHY-FIXES-2026-10-14.md).

Website release [7f8b5aa](https://github.com/hakiimm8/arayaweb/commit/7f8b5aad13a08f3d925e21802d5aef511bcd6a24) is on main; [Actions/Pages run 38577179872](https://github.com/hakiimm8/arayaweb/actions/runs/38577179872) succeeded. Published Home/Noris/ComAp checks confirm updated styles, correct navigation, preserved scopes/product counts and clear narrow-mobile application heading. Screenshots/JSON retained in the owner's docs. Existing WordPress production and private hosting staging remain unchanged.

## Hierarchy, mobile and navbar audit — completed 14 October 2026

Resumed at the owner's request and completed the remaining desktop navigation, brand mobile profile/FAQ/brief, service-sector and detailed-anchor checks. Confirmed narrow-mobile overlap on Industrial/Automation and ComAp application titles at 355 CSS pixels; comparison at 390px clears the ComAp title. Header height updating is incorrectly conditional on the removed page-index component. Settled desktop Services and cross-page Clients navigation pass, resolving the provisional readings. Documented prioritised hierarchy, grouping, copy-density, mobile-logo and active-nav issues plus a shared type/spacing specification. All 21 navbar destination IDs are valid; representative browser journeys and mobile Escape/menu behavior pass. Screenshots and JSON retained locally; no UI or production changes. [Completed review and proposed hierarchy](HIERARCHY-REVIEW-2026-10-14.md).

## Hierarchy, mobile and navbar audit — paused 14 October 2026

Owner requested a complete review of section hierarchy across Home, Noris and ComAp, then added mobile client-logo layout and navbar correctness. Captured desktop/narrow-mobile/390px evidence; inspected heading sizes, semantic structure and grouping. Confirmed equal Noris group/product heading sizes on mobile, repeated homepage service layers, dense ComAp introductions, irregular client-logo wrapping and missing persistent main-nav section tracking. All 21 navbar href/page/fragment destinations pass static validation; representative mobile/cross-page navigation and Escape behavior pass. Some desktop scroll-position and detailed-anchor clearance checks remain provisional. Owner explicitly paused work before review completion. No UI changes made; audit notes are local, uncommitted and unpushed. [Findings, evidence and resume checklist](HIERARCHY-AUDIT-IN-PROGRESS-2026-10-14.md).

## Approved GitHub SSH staging setup — 14 October 2026

Authorized the dedicated public key through cPanel and verified pinned-host SSH login. Created the GitHub `production` environment with a main-only branch policy and five SSH connection secrets; readback confirms their names and policy. Added a manually dispatched workflow that validates the selected successful main build, provenance, safe ZIP contents and hashes before transferring ZIP/manifest into a fresh private staging directory. Six regression tests and Bash syntax pass; independent critical review found no blocking or major issues. No PR triggers or live activation were added. [Implementation and verification](PRODUCTION-SSH-PLAN-2026-10-14.md).

Implementation commit [4a5ed21](https://github.com/hakiimm8/arayaweb/commit/4a5ed21d5c3de56a962a2f95c93a733c86f330cc) is on main. [Build/Pages 38536680421](https://github.com/hakiimm8/arayaweb/actions/runs/38536680421) and [manual staging 38536832005](https://github.com/hakiimm8/arayaweb/actions/runs/38536832005) succeeded. Independently downloaded and validated the CI artifact, matched its ZIP/manifest SHA-256 to SSH readback and confirmed private staging permissions 0700. Root entry-point hash still matches the backup; no root index.html or .htaccess was introduced. Production continues serving the existing WordPress site. Exact hashes and remaining limitations are in the staging record.

## Hosting backup and private production staging — 14 October 2026

Recovered browser access and continued the authorized cPanel preparation. Confirmed working Terminal, SSH/SFTP/SCP tooling and provider SSH port 2223; rsync is not on the account PATH. Created/read-checked a private active-site archive, downloaded it and matched its SHA-256; downloaded and integrity-checked the database, matching all 62 live tables. Restored the root entry point and WordPress routing file into a separate check folder and matched hashes. Exported 65 published legacy page/post URLs, including candidate theme/demo routes that need explicit migration decisions. Uploaded the clean `f66ada9` CI candidate privately and verified all 65 extracted files on Rumahweb. Production remains WordPress; no public-root replacement, root redirect change or new public staging URL. The owner subsequently approved dedicated SSH key authorization and GitHub environment secret setup; those are now configured, as recorded above. [Detailed hosting findings](PRODUCTION-DEPLOYMENT.md#hosting-continuation--14-october-2026).

## Production root preparation — 14 October 2026

Owner requested preparation for `https://arayainternusa.co.id/`. Read-only cPanel inspection verified `public_html` and the PHP entry-point redirect to `araya/`; SSH/Terminal/Git interfaces are available, but external SSH and the activation layout remain unverified. Added an isolated production build, target-aware indexing/canonical/OG/schema/sitemap checks, publication allowlist, ZIP/checksum/provenance packaging, and CI checks/artifact retention before preview deployment. No live upload workflow or credentials were enabled. [Deployment findings and runbook](PRODUCTION-DEPLOYMENT.md); [implementation plan](PRODUCTION-PLAN-2026-10-14.md). Local production tests (5), existing experience tests (6), loading tests (3), counter/date checks and both target validators pass. Independent review caught the preview crawl/noindex interaction and generated-date source-provenance issue; both fixed and re-reviewed with no remaining major finding. No PR-triggered workflows remain. Production WordPress remains unchanged.

Preparation release [21f6e36](https://github.com/hakiimm8/arayaweb/commit/21f6e367c727066263756e62f4df2ca9480fa8dc) pushed to main. [Actions run 38514257998](https://github.com/hakiimm8/arayaweb/actions/runs/38514257998) succeeded, including validation, production artifact retention and Pages publication. Downloaded the CI production package locally and verified all 65 file checksums, ZIP checksum, source commit and `source_tree_dirty: false`. Artifact name: `araya-production-21f6e367c727066263756e62f4df2ca9480fa8dc`; approximately 2 MB. This is a checked site payload, not a completed hosting cutover; the runbook's access, backup, routing and activation prerequisites still apply.

## Final service-sector repetition cleanup — 14 October 2026

Removed the missed per-sector Noris/ComAp promotions, What to send us lists and Discuss work buttons from all three service disclosures. All 30 service scopes remain; Brand Partners and final Contact are shared once. Regression test first failed in each sector and now passes; browser confirms zero repeated action blocks. [Details and evidence](SERVICE-SECTOR-CLEANUP-2026-10-14.md). Published release [3aecf59](https://github.com/hakiimm8/arayaweb/commit/3aecf59c63a5e53bf56404fab648a031f1c11958); [Pages deployment](https://github.com/hakiimm8/arayaweb/actions/runs/38511742944) succeeded. Published homepage matches the artifact and all three sector-removal checks pass.

## Loading, counters and original branding — 14 October 2026

Investigated late pictures and recent animation delays. Added matching hero preloads/early low-priority small images; removed large-wrapper fades/delays. Added finite project/age counters, preserved Jakarta rollover, removed Leadership and changed tab branding. Traced owner company-profile artwork into sharp header/tab SVGs. Tests and independent review pass. See [diagnosis, decisions and verification](LOADING-COUNTERS-AND-BRANDING-2026-10-14.md). Published release [fe80362](https://github.com/hakiimm8/arayaweb/commit/fe80362574d96b1ec99cc1d8cae81e9f760cea15); [Pages deployment](https://github.com/hakiimm8/arayaweb/actions/runs/38509655085) succeeded. Fourteen deployed files return 200 and match the verified artifact.

## Simplified brand guides and motion — 14 October 2026

Owner-directed simplification removes repeated actions, task layers, cross-page promotion and extra menu choices. Noris has two visible product groups; ComAp Contents has Applications and Products. Added motion, removed logo pause controls, corrected labels/nav/office sentence, removed duplicate service equipment lists and added and many more. See [current decisions and verification](BRAND-SIMPLIFICATION-AND-MOTION-2026-10-14.md). Published release [b54d1fa](https://github.com/hakiimm8/arayaweb/commit/b54d1faeef1f1fa868c08ed2fc93f2f6989083f5); [Pages deployment](https://github.com/hakiimm8/arayaweb/actions/runs/38506164232) succeeded. All eleven deployed HTML/sitemap/style/script files return 200 and match the verified artifact. Earlier navigation descriptions below are historical.

## Brand content flow and Contents — 14 October 2026

Reviewed both long guides; added grouped detailed Contents and persistent return access. Noris task choices now precede the catalogue. All 18 ComAp applications, 14 total product families, diagrams and contextual enquiries retained. Local build, checks, five experience tests, automatic-year tests and independent review passed. See [findings and evidence](BRAND-CONTENTS-2026-10-14.md). Published release [612181c](https://github.com/hakiimm8/arayaweb/commit/612181cb62b6a613146359a656194f44c303252d); [Pages deployment](https://github.com/hakiimm8/arayaweb/actions/runs/38499051427) succeeded. All eleven published HTML/sitemap/style/script files return HTTP 200 and match the verified artifact.

## Single landing page and automatic years — 14 October 2026

Implemented one Araya landing page plus dedicated Noris/ComAp guides. Common requests removed; full services and enquiries are on the homepage. Legacy service bookmarks redirect to their matching anchors. Automatic company age/copyright follow Jakarta time, including New Year and resumed tabs. Company labels are Noris Group GmbH and ComAp a.s. Local/static/clock tests and independent review passed; see [implementation record](LANDING-AND-DATES-2026-10-14.md). Published release [dac0b92](https://github.com/hakiimm8/arayaweb/commit/dac0b92eac714fead13f1d2957faa0487d1b5b53); [Pages deployment](https://github.com/hakiimm8/arayaweb/actions/runs/38477724617) succeeded. All eleven published HTML/sitemap/script/style files checked return 200 and match the verified artifact. Earlier six-page content architecture below is historical.

## Approved copy decisions — 14 October 2026

Implemented owner selections and the follow-up certified wording. Age is 17 years in 2026. Marine has ten scopes; ComAp publishes eighteen applications. Preview-only visible footer text removed. See [Content decisions](CONTENT-DECISIONS-2026-10-14.md). Published release [c92ba45](https://github.com/hakiimm8/arayaweb/commit/c92ba4524cb85d2354bda8f8dd159478cbca7b93); [Pages deployment](https://github.com/hakiimm8/arayaweb/actions/runs/38475579209) succeeded. All six published HTML routes return 200 and match the local verified artifact. Earlier working-practices wording below is historical and superseded.

## Branch office correction — 14 October 2026

Removed Sidoarjo-based team wording. Added the owner-confirmed Sidoarjo and Jakarta (Townhouse PIK) branch offices to the shared contact details, About copy and structured locations. Exact Jakarta unit/street/postal details were not supplied. Release [ff94e52](https://github.com/hakiimm8/arayaweb/commit/ff94e522261fed5e63a1df2cd14d43ab4f5fd064) deployed successfully in [Pages run 38473939229](https://github.com/hakiimm8/arayaweb/actions/runs/38473939229). Published homepage returns 200, includes Townhouse PIK and omits the old team wording. Local six-page checks and structured-location assertions passed.

## Experience improvements — 14 October 2026

Implemented and verified professional company positioning, persistent inner-page navigation, contextual enquiries, contrast/type/disclosure fixes and additional motion. Certifications omitted at the owner’s request. Full change and evidence record: [Implemented improvements](IMPROVEMENTS-2026-10-14.md). Website-content release [921909b](https://github.com/hakiimm8/arayaweb/commit/921909bf355c1ec6454f63127ea26a12e378daa1) deployed successfully in [Pages run 38473028516](https://github.com/hakiimm8/arayaweb/actions/runs/38473028516). All six HTML routes and both shared assets return 200 and match local verified bytes. Hosted browser re-opening failed; visual/interaction evidence is local.

## Initial NORINET research — 9 October 2026 (historical)

Read and rendered both pages of the owner's supplied brochure; explained the onboard gateway, cloud monitoring, vessel/fleet dashboards, reports and integration. Recorded the printed V01.02 / October 2019 revision, compared it with the current manufacturer noriNet page, and saved suggested website wording and limits in [NORINET research](NORINET-RESEARCH.md). That initial research commit was documentation only. It is superseded by the implemented NORINET section recorded below.

Updated 9 October 2026, Asia/Jakarta. Historical session evidence; no ongoing monitoring or fresh production audit is implied.

## Reference-only content — 9 October 2026

Owner direction: the new site must not show Araya claims that the reference (live arayainternusa.co.id and the company profile PDF) does not make. Reviewed every statement on the home, marine, industrial and automation pages against both sources; details and the removed/kept lists are in [Content sources](CONTENT-SOURCES.md#reference-only-content-rule--9-october-2026).

- **Home:** feature strip, "Selected clients" sentence and trademark note removed (owner request). Hero, "What we do" and clients copy rewritten from the reference mission and "Partners Who Trust Araya Internusa" wording. Common requests now say "Fire alarm & monitoring" and "Generator systems". Schema description and `knowsAbout` follow the same terms.
- **Marine:** tank/cargo monitoring card removed (11 scopes). Scopes trimmed to reference wording; fire doors added.
- **Industrial / Automation:** scope descriptions trimmed to reference wording; design/commissioning claims removed.
- **Not changed:** layout and styling, apart from removing the strip and right-aligning the logo Pause button now that the note beside it is gone. Noris/ComAp manufacturer content and owner-supplied 1,500+, regions and WhatsApp kept.
- **Checks:** `build.py`, `check.py`, `node --check` passed. Screenshots of home, marine, industrial and automation at 1440px and 390px over local HTTP: no horizontal overflow, no console errors.

## Reproducible build — 9 October 2026

`tools/build.py` hashed the raw bytes of `site.css`/`site.js` for the `?v=` cache-bust query. On a Windows checkout (`core.autocrlf=true`) those files have CRLF line endings, so a rebuild changed the hash in all six pages without any content change. The hash now normalises CRLF to LF first; a Windows rebuild reproduces the committed pages byte for byte (`git status` clean, CSS `2e2316f7ac`). No page content, styling or behaviour changed. The "Current release" table below was also corrected to list the Automation page and the current scope counts.

## Content restructure — 9 October 2026

Deployed from `main` at [`541345c`](https://github.com/hakiimm8/arayaweb/commit/541345c62dee0caf8a15f0d7c3ae8ede2b389291) in [Pages run 37896406947](https://github.com/hakiimm8/arayaweb/actions/runs/37896406947), which succeeded. All six routes, `sitemap.xml` and the new assets return 200 on the published preview. The published logo strip loads all 14 images and animates at 1440px and 390px; it stays static with reduced motion.

Owner direction: keep the existing design, change content only; English only; show what Araya does and its clients instead of per-project case studies; present Araya as multi-brand, with Noris and ComAp as featured partners; keep the long brand guides but tidy their content; improve SEO. A redesign was trialled and rejected ("too mainstream"); none of it ships.

- **Home:** WhatsApp-first hero CTAs instead of brand buttons, and concrete feature strip (guarantee, specialist backup, one team). About now includes the founding story and leadership. The services section has three cards plus 12 "common requests" deep links. New Our Clients section (logos, 1,500+, regions), and brand partners plus a multi-brand equipment list.
- **Service pages:** Marine (12 scopes), Industrial (8) and the new Automation & Electrical page (12), each with an "equipment we work on" list, featured partner technology and an enquiry checklist.
- **Brand guides:** positive wording replaces internal caveats. Fixed enlarge-diagram accessible names and the diagram viewer's default source link.
- **SEO:** titles ≤60 characters; ProfessionalService/LocalBusiness schema with address and hours; BreadcrumbList, Service and FAQPage schema; 1200×630 JPEG share image; Twitter card; `sitemap.xml`. Preview remains `noindex, nofollow`.
- **Performance (no visual change):** the `js` class is now set inline, removing the mobile layout shift. Correctly proportioned logo file, responsive hero/card images and correct image dimensions.
- **Checks:** `python tools/check.py` passed (6 pages). Local screenshots at 1440px and 390px showed no overflow and no console errors. Local Lighthouse mobile: home 100/95/100/66, ComAp 99/96/100/66, CLS 0 (was 0.262). SEO 66 reflects intentional noindex.
- **Client logo strip (follow-up):** seven client logos from higher-quality sources scroll continuously, pause on hover, and have a Pause/Play button (WCAG 2.2.2). A static, wrapped row is shown when the visitor prefers reduced motion. All 14 logo images (two copies for seamless looping) load at 1440px and 390px; logos are not lazy-loaded because sideways-clipped images would not load. See CONTENT-SOURCES.md for sources.
- **Still open from the audit (design decisions deferred):** 9–11px text, orange-on-grey contrast and the "2009" badge contrast.

## Published baseline before 14 October improvements

- **Preview:** https://hakiimm8.github.io/arayaweb/
- **Website-content commit:** [`541345c62dee0caf8a15f0d7c3ae8ede2b389291`](https://github.com/hakiimm8/arayaweb/commit/541345c62dee0caf8a15f0d7c3ae8ede2b389291).
- **Deployment:** [Pages run 37896406947](https://github.com/hakiimm8/arayaweb/actions/runs/37896406947), succeeded.
- **Production:** https://arayainternusa.co.id/araya/ remains unchanged.
- **Design:** original Araya artwork and orange/charcoal/white Space Grotesk styling.
- **Publication:** only `public/`; all six pages intentionally `noindex, nofollow`.

The scope table below reflects the 14 October published implementation. The historical 541345c baseline above had twelve Marine scopes; the current release carries the reference-only eleven-scope version.

| Page | Implemented scope |
| --- | --- |
| [Home](https://hakiimm8.github.io/arayaweb/) | WhatsApp-first hero, founding story and leadership, three service cards with 12 common-request links, client logos (7 clients; desktop motion/mobile grid), owner-supplied 1,500+ total and Indonesian regions, featured partners plus multi-brand equipment list, contacts. |
| [Marine](https://hakiimm8.github.io/arayaweb/marine/) | 10 scope areas: alarms, safety, engines, generators, propulsion, navigation, automation, cranes, HVAC/refrigeration, and retrofit. Equipment list, featured partners, enquiry checklist. |
| [Industrial](https://hakiimm8.github.io/arayaweb/industrial/) | 8 scope areas: machinery, wire-cut/EDM, cutting, production machines, cranes, generators, electrical and automation. Equipment list, featured partners, enquiry checklist. |
| [Automation & Electrical](https://hakiimm8.github.io/arayaweb/automation/) | 12 scope areas: PLC, SCADA, instrumentation, panels, drives, motors, hazardous area, protection, power, earthing, gensets and electronics. Nine equipment groups, featured partners, enquiry checklist. |
| [Noris](https://hakiimm8.github.io/arayaweb/noris/) | Eight product areas: speed, temperature, pressure, instruments, signal processing, noriMos, noriStar and noriNet. Brand profile, product pictures in every family, applications, references, enquiry brief and FAQs. |
| [ComAp](https://hakiimm8.github.io/arayaweb/comap/) | 18 detailed applications across marine, power generation and smart energy, plus six product areas: engine control, paralleling/load sharing, marine PMS, single-generator control, InteliSCADA and WebSupervisor. Brand profile, product pictures in every family, applications, references, enquiry brief and FAQs. |

WhatsApp is owner-supplied +62 81326396262, linked as https://wa.me/6281326396262. No enquiry message was sent during checks.

## Release history

The initial entries were recorded on 8 October 2026; subsequent navigation work is listed below them. Commits/runs identify the evidence more precisely than inferred times.

| Commit | Change | Deployment evidence |
| --- | --- | --- |
| `1102b80` → `a0a1dc6` | Existing-style homepage and initial brand pages; accessible orange contrast and sticky navigation correction. | [37751836932](https://github.com/hakiimm8/arayaweb/actions/runs/37751836932), succeeded for `a0a1dc6`. |
| `1f771a3` | Initial public audit/handoff documentation. | Documentation update; page-content baseline unchanged. |
| `c5dcb49` | Owner WhatsApp added to shared contact section. | [37754660622](https://github.com/hakiimm8/arayaweb/actions/runs/37754660622), succeeded. |
| `1465575` | Noris instruments/sensors; ComAp engine control/PMS/load sharing; owner project count and geography. | [37756296482](https://github.com/hakiimm8/arayaweb/actions/runs/37756296482), succeeded. |
| `2b45cc4` | Recreated SVG logo. **Rejected by owner and superseded; do not restore.** | [37775308617](https://github.com/hakiimm8/arayaweb/actions/runs/37775308617), succeeded historically. |
| `5495ed6` | Original transparent logo restored unchanged, original lockup proportions corrected; rejected SVG removed. | [37778054483](https://github.com/hakiimm8/arayaweb/actions/runs/37778054483), succeeded. |
| `7f169d7` | Marine/industrial pages, homepage scopes, initial product portfolios/images, CSS content-hash URL. | [37781023786](https://github.com/hakiimm8/arayaweb/actions/runs/37781023786), succeeded. |
| `e866993` | Researched dedicated brand guides, product indexes, profiles, applications, enquiry briefs and accessible FAQs. | [37782440114](https://github.com/hakiimm8/arayaweb/actions/runs/37782440114), succeeded. |
| `b34794b` | Consolidated documentation index, release history and current-state notes. | Documentation-only; public artifact unchanged. |
| `030a205` | Separate Noris/ComAp header links and homepage buttons. Header arrangement superseded by the following owner request; separate homepage buttons retained. | [37866938106](https://github.com/hakiimm8/arayaweb/actions/runs/37866938106), succeeded; published navigation checks passed. |
| `f19cc41` | noriNet remote vessel/fleet monitoring, official dashboard and zoomable architecture diagram, flow explanation, selection inputs and FAQ. | [37880869568](https://github.com/hakiimm8/arayaweb/actions/runs/37880869568), succeeded; published checks passed at 1280/390/360px. |
| `c37c534` | Ten additional application diagrams (13 total) and accessible fit/zoom viewer, with native original-image fallback. | [37879114243](https://github.com/hakiimm8/arayaweb/actions/runs/37879114243), succeeded; published diagram/viewer checks passed. |
| `52d954e` | Detailed ComAp application guide: 19 explanations, three system diagrams, application-first navigation and expandable sections. | [37878202684](https://github.com/hakiimm8/arayaweb/actions/runs/37878202684), succeeded; published application checks passed. |
| `de91d39` | Eleven new manufacturer images; all 13 brand product sections illustrated, credited and lazy loaded. | [37868242535](https://github.com/hakiimm8/arayaweb/actions/runs/37868242535), succeeded; published desktop/mobile image checks passed. |
| `b51bc47` | Brand Partners dropdown containing separate Noris/ComAp links; header/footer links generated from shared brand data. | [37867253415](https://github.com/hakiimm8/arayaweb/actions/runs/37867253415), succeeded; published dropdown checks passed. |

The early navy design concepts and two generated logo attempts were not used in the current site. Preserve the restored original symbol and lettering.

## Verification evidence

| Check | Recorded result |
| --- | --- |
| Build/static audit | `python tools/build.py` and `python tools/check.py` passed; five routes, local assets/fragments, metadata, one H1, alt text, font, publication exclusions and no-PR workflow checked. |
| JavaScript / whitespace | `node --check public/assets/site.js` and `git diff --check` passed on the website release. |
| Brand layouts | Local and published pages checked at 1280×900 and 390×844 in separate headless Edge via bundled Playwright; Browser plugin/skill unavailable. |
| Runtime/assets | No page/console/HTTP errors, broken images or horizontal overflow observed in the final brand checks. Original logo and product photographs loaded. |
| Interaction | Homepage → Noris → ComAp passed; product-index anchors reached content below sticky header; FAQs opened/closed with Enter; WhatsApp destinations matched owner number. |
| Correction | Mobile application text initially occupied a narrow column. Grid placement fixed; repeat checks confirmed readable 299px content width at 390px. |
| Earlier service release | All five routes checked at desktop/mobile widths; homepage → marine → ComAp and mobile menu Escape closing passed. |
| Brand Partners dropdown | Local and published checks across all five routes at 1280px, 1024px and 390px passed: destinations, opening by click/Enter, Escape focus return, outside-click closing, mobile close after navigation, independent homepage buttons and no-JavaScript navigation. No overflow/page/console/HTTP errors. |

Local evidence is retained as `brand-guides-published-{noris,comap}-{1280,390}.png` and corresponding product/application/FAQ screenshots. Earlier five-route evidence uses `project-details-published-`. Full local verification notes and scripts are retained by the owner, outside this repository.

Latest navigation screenshots use `brand-dropdown-published-{1280,1024,390}.png`. The owner selected Brand Partners for future expansion; Noris and ComAp remain individual entries and dedicated pages. Native details/summary supplies the dropdown, with scripted closing/focus behaviour. JavaScript URLs now include a content hash as well as CSS URLs. Follow [Brand maintenance](BRAND-MAINTENANCE.md) to add a future partner; homepage featured cards are maintained separately.

## Evidence limits and open work

- Original production Lighthouse lab baseline: performance mobile 37/desktop 76; SEO 83 on both. Raw reports were not retained. No new production speed or ranking measurement is claimed.
- Static preview checks do not validate WordPress/Elementor editing, PHP/database behaviour, mail delivery, calling, production hosting or every browser/viewport.
- Distributor relationship, 1,500+ project total and geographic coverage are owner statements. Product portfolios are manufacturer examples, not confirmed stock, blanket approvals, exclusivity or completed Araya installations. Exact sources and image provenance are in [Content sources](CONTENT-SOURCES.md).
- Before production rollout: review copy/product scope, contact delivery and image permissions; establish verified backup and administrator/database access; apply selected content/settings changes; address demo URLs, metadata/schema/sitemap, contact destinations and performance findings from [Project notes](PROJECT-NOTES.md).
- Keep `/araya/` for the first release; review redirect or domain-root migration separately. Rerun comparable production audits and retain reports after deployment.

## Maintenance and publishing

Edit shared pages in `tools/build.py`, researched brand data in `tools/brand_profiles.py`, brand rendering in `tools/brand_pages.py`, styling in `public/assets/site.css` and menu behaviour in `public/assets/site.js`. Rebuild generated HTML after source changes. Manufacturer image refetch is optional via `tools/fetch_brand_assets.py`.

Validate the changed desktop/mobile flow, then publish the preview by pushing the reviewed change to `main`. Pages deploys on default-branch pushes or manual dispatch; no `pull_request` or `pull_request_target` triggers. Documentation-only pushes can redeploy the same public artifact. Record website-content commit separately from later documentation commits. Never include skip-CI instructions in merge commits.

For a preview rollback, revert the unwanted site commit on `main`, push, and verify the resulting Pages deployment. Select a known accepted release; the recreated-logo commit is rejected. Production rollback is separate and requires its own verified files/database backup.

After each change, update this record with request, sources, decision, affected routes/files, checks, defects/corrections, commit/run and pending work. Keep historical entries labelled when superseded.


## Product pictures — 9 October 2026

Owner requested more pictures on the Noris and ComAp pages. Added six Noris assets (marine temperature probes, pressure transmitter, noriMeter instrument, signal-processing devices, noriMos display and noriStar controls) and five ComAp assets (InteliDrive 700 Marine, InteliGen 1000 Marine, InteliLite 4 AMF 25, InteliSCADA and WebSupervisor). Each of the 13 product families now has a captioned, manufacturer-linked picture; the existing speed-sensor and InteliGen 500 G2 hero assets are reused in their product sections. New WebP assets total 285,534 bytes; below-hero images use lazy loading, async decoding, explicit dimensions and contain fit. Existing design, original logo, menu, contacts and preview noindex retained.

Local static/build/JavaScript/whitespace checks passed. Headless Edge via bundled Playwright checked both brands at 1280×900 and 390×844: all 26 product figure checks loaded, intrinsic dimensions matched, alt text and linked credits present, contain fit and lazy loading applied, no overflow or page/console/HTTP errors. Brand Partners navigation and keyboard Escape focus return passed. Screenshot review confirmed readable desktop/mobile product layouts. Local evidence: `brand-pictures-local-*.png`, `brand-pictures-local.json`, `check-brand-pictures.cjs` and manufacturer contact sheet, retained outside the public repository. Published release verification is recorded in the current-release entry when deployed. No new Lighthouse measurement or performance-score improvement is claimed.

Published verification: Pages run 37868242535 succeeded for de91d39. The same image checks passed on GitHub Pages at 1280x900 and 390x844: 26 loaded figures, correct dimensions/alt/source credits, no overflow or runtime/HTTP errors, and Brand Partners navigation/focus passed. Evidence: `brand-pictures-published-*.png` and `brand-pictures-published.json`, stored locally.


## Detailed ComAp applications — 9 October 2026

Owner requested application detail following screenshots of the ComAp Applications menu. Added an application guide before products: Marine (4), Power generation (10, including a dedicated synchronisation/load-sharing explanation) and Smart energy management (5). All 19 explanations have a purpose, typical system, control functions, example families, enquiry inputs, related anchors and a manufacturer source. Added three credited manufacturer system diagrams (128,048 bytes), full-size links, group navigation, native expandable sections, and application hash opening. Existing Araya style/logo, product photos, contact destinations, partner menu and preview noindex remain.

Sources and scope distinctions are in COMAP-APPLICATIONS.md. Spot Price Dispatch is explicitly identified as currently available in Australia and Singapore, not offered as an Indonesian tariff service. Specialist applications are manufacturer portfolio examples, not additional Araya project-history, certification or inventory claims.

Local build/static audit, JavaScript syntax and whitespace passed. Browser checks in headless Edge via bundled Playwright passed at 1280x900, 768x900, 390x844 and 360x844: all 76 application instances opened/closed by keyboard, four explanation fields each, group navigation, direct hashes, related application opening, product CTA, owner WhatsApp destination, three loaded diagrams with correct dimensions, larger-image tabs and no horizontal overflow or page/console/HTTP errors. Native application expansion also passed with JavaScript disabled. Existing Noris/ComAp product-image and Brand Partners navigation/focus checks passed at 1280/390px. Visually inspected desktop/mobile hero, marine overview, PMS and BESS explanations. Local evidence prefix: comap-applications-local-; source JSON and scripts/screenshots retained outside this repository. No Lighthouse or production ranking remeasurement was performed.

Published application release: 52d954e04a60c6442b7e9408594a41779640c30d deployed successfully in Pages run 37878202684. Repeat application QA passed on GitHub Pages at 1280/768/390/360px: all 19 entries per width, keyboard expansion, group/deep/related/product links, diagram dimensions and full-size views, WhatsApp, no overflow/runtime/HTTP errors and native expansion without JavaScript. Evidence prefix comap-applications-published-. Static public-doc links also passed.


## Expanded diagrams and viewer — 9 October 2026

Owner requested the manufacturer diagrams, supplying the marine AC PMS screenshot. Added ten contextual diagrams alongside the three existing group drawings: marine DC/hybrid power, shore connection, auxiliary engine, mechanical/electric propulsion, prime power, off-grid hybrid, CHP, fuel cells and BESS. The thirteen diagrams are unchanged official WebP images, credited and linked to source pages. New assets total 398,948 bytes; inline images are lazy loaded with explicit dimensions and descriptive alt text.

Added a native dialog with Fit, 100–300% zoom, image scrolling, source/title display, Close/Escape/backdrop handling, background scroll lock and keyboard focus return. Image links remain usable without JavaScript. Application explanations and original Araya styling/photography/logo are retained. Sources and viewer maintenance are documented in COMAP-APPLICATIONS.md and BRAND-MAINTENANCE.md.

Local static/build/JavaScript/whitespace checks passed. Existing application checks passed at 1280/768/390/360px and product-picture/Brand Partners checks at 1280/390px. Diagram QA covers all thirteen images at 1280/390/360px: loading, title/source binding, fit dimensions, zoom limits and reset, scrolling, focus containment, Close/Escape/backdrop, scroll unlock and focus return. No JavaScript fallback opens the local image in a new tab. No page/console/HTTP errors or page overflow observed. Two pre-publication defects were reproduced and corrected: Fit initially constrained only width for tall diagrams (BESS image 651px vs 588px available), and browser Tab traversal temporarily moved to the document body at the modal boundary. Fit now includes height and explicit Tab wrapping retains focus. Local evidence prefix diagram-viewer-local-, updated application evidence comap-applications-diagrams-local.json, and diagram-regression.json; screenshots/source contact sheet retained outside the public repository. No Lighthouse or production SEO score is claimed.

Published diagram release c37c5342309f7fafbf0371aeb5672d9088c43f24 deployed successfully in Pages run 37879114243. Repeat checks passed on GitHub Pages for all thirteen diagrams at 1280/390/360px: loading/source/title, fit within height and width, zoom limits/reset, scroll, focus containment/return, Close/Escape/backdrop and no-JavaScript original-image fallback. No page overflow or page/console/HTTP errors. Evidence prefix diagram-viewer-published-. Public local-document links passed.


## NORINET implementation — 9 October 2026

Added noriNet as Noris's eighth product area: manufacturer dashboard picture, full-width vessel-to-shore architecture diagram, collection/interface/cloud flow, MQTT telemetry and VPN service explanation, selection inputs, application anchor and noriMos comparison FAQ. The shared diagram viewer now attributes the selected brand correctly. Two unchanged manufacturer WebP assets total 91,210 bytes; no owner PDF is publicly redistributed.

Local checks passed in headless Edge at 1280/390/360px: finder/anchor, both images and actual dimensions, Fit/zoom/scroll, keyboard focus containment and Escape return, Close, FAQ, owner WhatsApp, no-JavaScript image fallback, ComAp source-credit regression, and no runtime/HTTP errors or horizontal overflow. Static build/check and JavaScript syntax passed. Source and historical brochure-version details are in NORINET-RESEARCH.md. Website-content commit f19cc41c7c599d42f6d2b165aa19822d1baf9594 deployed successfully in Pages run 37880869568. The same NORINET checks passed on the published site at 1280/390/360px, including both brand credits and the no-JavaScript fallback. Evidence prefix: norinet-published-.

## Regional ship-service keyword comparison — 4 November 2026

Completed the same 56-keyword Keyword Planner historical comparison for Indonesia, Jakarta province, Batam city and the five Indonesian Kalimantan provinces combined. Includes the new `panel kelistrikan kapal` phrase, kept distinct from `panel listrik kapal`. Verified matching October 2025–September 2026 period, Google network and keyword sets; preserved original exports and UI evidence privately under `.qa/ads-regions-2026-11-04/`.

Private report and five evidence Pages saved and read back. Report details and methods: [SHIP-REGIONAL-KEYWORDS-2026-11-04.md](SHIP-REGIONAL-KEYWORDS-2026-11-04.md). Trends national/Jakarta checks are separated from Planner volume; Batam Trends selection unavailable and no combined Kalimantan Trends series claimed. Research-plan location restored to Surabaya city + Gresik Regency. No campaign, website, budget or launch changes; no commit or push.

### Combined Surabaya–Gresik and broader candidates — 4 November 2026

Added Surabaya city + Gresik Regency as one combined report column. Expanded discovery: 108 Indonesian keyword ideas; measured 28 new candidates across all five requested areas, using matching 84-keyword research exports (73 Indonesian-focus + 11 historic English terms). National monitoring kapal and mesin kapal are in the 1,000–10,000 monthly bucket; Surabaya–Gresik monitoring kapal is 100–1,000. Specific installation/maintenance/service phrases mostly report 10–100. Volume is not conversion evidence; monitoring can overlap position tracking. Report and source Pages updated and read back; documentation and private raw evidence saved. Research-only changes, scope restored to Surabaya + Gresik; no launch, campaign change, budget change, commit or push. See SHIP-REGIONAL-KEYWORDS-2026-11-04.md.

### Genset paralleling and AE/ME follow-up — 4 November 2026

Owner proposed load sharing, synchronisation, parallel gensets and AE/ME engine repair. Checked 14 additional research phrases for Surabaya city + Gresik Regency only; plan now contains 98 keywords. Load sharing genset, sinkronisasi genset, perbaikan mesin kapal and overhaul mesin kapal each report 10–100/month; paralel/pararel genset, ship-specific sync/load-sharing variants and AE/ME abbreviation repair phrases have no reported volume. Proposed three themes: electrical/panels, genset paralleling, and AE/ME repair/overhaul. Documented in GENSET-AE-ME-KEYWORDS-2026-11-04.md and revised SHIP-KEYWORD-SHORTLIST-2026-11-04.md. No campaign edits, launch, budget changes, commit or push.
