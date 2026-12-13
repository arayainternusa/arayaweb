# Three ship-service ad groups — preparation package

Prepared 27 October 2026 for PT Araya Internusa, Ads customer XXX-XXX-XXXX. **No launch authorised. Owner selected Rp100,000 total for a seven-day first test.** This supersedes the earlier daily-budget proposals below.

## Latest budget decision

Switched the construction draft to Campaign total budget, Rp100,000, with a seven-day provisional window of 28 October–3 November 2026. Calendar dates are placeholders to make the draft concrete; reset to the actual approved launch window before publishing. Average pacing is about Rp14,286/day, not a daily charge or daily ceiling. Campaign-total budget is the overall campaign advertising-cost ceiling under Google's rules. Explicit launch approval remains required; no campaign was published. This replaces the Rp25,000/day draft and Google's earlier automatic suggestions. Sources: [total budgets](https://support.google.com/google-ads/answer/10486938/about-campaign-total-budgets), checked 27 October 2026.

## Contents

Latest owner decision, 4 November 2026: Indonesian-only advertising. The generated package now contains three Indonesian ads and Indonesian positive-keyword candidates; English ad variants remain historical reference copy outside the generated package. Familiar technical terms remain. All ads explicitly cover perawatan, perbaikan, upgrade and retrofit. English negative keywords remain exclusions only. Research evidence and rounded regional estimates are documented in ../../SEARCH-TERM-EVIDENCE-2026-11-04.md. This revision is local; the Google Ads web draft was not edited or launched.

- `ad-content.json`: three complete Indonesian responsive search ad drafts, one for each group.
- `responsive-search-ads.csv`: three ads, each explicitly Paused, eight headlines and three descriptions.
- `keywords.csv`: twenty-four Paused positive keyword rows; four terms per group in Exact and Phrase forms. These narrow service-fit candidates mostly lack reported Planner volume; they are not presented as twenty-four proven-demand terms.
- `ad-groups.csv`: three Paused group rows.
- `campaign-negatives.csv`: ten campaign-level negative-phrase candidates.

Generated from the reviewed copy using `python tools/prepare_ship_ads.py`. Validates counts and character limits. These files follow documented Editor column conventions but **have not been imported or validated inside Google Ads Editor**. Check column mappings, entity recognition and all proposed changes in Editor before using them. Negative-keyword import must be mapped to campaign scope; do not accidentally create positive keywords. All three positive groups, ads and keywords must remain Paused.

This is a content package, not a complete campaign-configuration import. It intentionally omits budget, bids and location IDs. Do not let an import create a default-enabled campaign. Create or select the correct paused Search campaign, confirm its account, locations, networks and measurement settings, then review/import the content. Web construction drafts are not necessarily available as normal campaign entities in Editor; avoid duplicating them.

## Google Ads account state verified this session

Saved a web construction draft named **ARAYA | Ship Services | Surabaya-Gresik | DRAFT**, draft ID **[ID removed]**, construction campaign ID **[ID removed]**. Account overview confirmed a Draft campaign card and **0 campaigns** after exiting. No Publish button was pressed.

The last detailed web draft inspection found one default-named group, **Ad group 1**, for electrical/automation: ten Exact/Phrase keyword entries and its Indonesian ad. All three named groups and three revised Indonesian ads are complete in this local package. The web construction UI inspected did not expose additional-group or additional-ad creation controls before publication; do not claim the complete package is already uploaded.

Saved draft settings: Surabaya city + Gresik Regency; Presence targeting; Search Partners OFF; Display OFF; AI Max/text customization/final URL expansion OFF; campaign suffix `utm_source=google&utm_medium=cpc&utm_campaign=araya_ej_services`. This suffix uses existing website measurement allowlists. Clicks selected as a provisional draft bidding focus; no CPC cap or approved bid exists. No Search language control was present in this setup UI. Google now matches Search ad language automatically; owner selected Indonesian-only ad copy. Do not claim this strictly blocks every English query.

Initial setup restored Google's suggested **IDR243,987 average daily budget** when the field was left empty. After the owner requested a lower budget, the agent selected and saved **IDR25,000/day** as the draft amount. This is a preparation setting, not launch approval; the owner did not specify the exact lower amount. Total test exposure and a per-click cap remain undecided. Do not publish until those decisions and explicit launch approval are obtained. Forecasts changed from Keyword Planner and changed again with the lower budget; they are modelled scenarios, not validated demand, pricing or expected orders.

Choosing Contact in the mandatory setup step automatically created an unverified Website conversion named Contact (ID **[ID removed]**). Corrected it from Primary to **Secondary action not used for bidding optimization**, saved and reopened its settings to verify persistence. It is not connected to the existing GA4 contact_click event and no new tag was installed. No enhanced conversions or user-provided data collection was enabled. Before eventual launch, review/remove this unused action or deliberately implement a verified outcome; never report it as a real enquiry. Existing consent-controlled traffic and contact-click measurement remains the source for website observations.

## Before any launch

Confirm full upload of all groups/ads and negatives, permitted advertiser/business identity, budgets and total exposure, bidding limits, geographic coverage, measurement goals and conversion roles. Verify each live URL deep link expands the correct service detail. Keep clicks, received enquiries, qualified leads, quotations and orders separate. Get explicit launch authorisation.

## Primary references checked 27 October 2026

- [CSV columns](https://support.google.com/google-ads/editor/answer/57747?hl=en)
- [Import CSV and review proposed changes](https://support.google.com/google-ads/editor/answer/30564?hl=en)
- [Keyword match types](https://support.google.com/google-ads/editor/answer/47635?hl=en)
- [Pause campaigns](https://support.google.com/google-ads/editor/answer/30571?hl=en)
- [Create a Search campaign and save drafts](https://support.google.com/google-ads/answer/9510373?hl=en-en)
