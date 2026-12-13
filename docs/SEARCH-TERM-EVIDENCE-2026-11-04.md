# Regional search-term evidence — 4 November 2026

The owner asked to replace language/wording assumptions with Google data for Surabaya and Gresik. Inspected GA4, Search Console and the saved Google Ads Keyword Planner research plan through Edge. No advertising campaign was edited or launched.

## Analytics and actual visitor queries

GA4 property 560191836 Home, 28 October–3 November 2026: 12 active users; 9 Organic Search sessions; the city card shows 3 active users in Surabaya. These are different measures and populations. Do not infer that the three Surabaya users generated the nine organic sessions, or that they were prospects rather than staff/test traffic. The city card did not list Gresik; this is not proof of zero Gresik visitors.

Admin → Product links → Search Console links explicitly says “No links yet. Click Link to create one.” Search Console under the owner's Google login opens its Welcome / Add a website screen. No site property or query report was available in this inspected account. No Search Console property was created or verified during this check.

Google's Queries report uses a linked Search Console property; its dimensions are query, country and device category, not GA4 City. A query-by-Surabaya/Gresik report cannot be inferred by combining those incompatible reports. See [Queries report](https://support.google.com/analytics/answer/13682862?co=GENIE.Platform%3DDesktop&hl=en) and [Search Console integration](https://support.google.com/analytics/answer/10737381?hl=en).

## Regional Keyword Planner evidence

Reopened the saved research plan `ARAYA | Ship Services | Surabaya-Gresik | Research`, ID [ID removed], in Ads customer XXX-XXX-XXXX. Verified targeting explicitly shows **Gresik Regency, East Java, Indonesia and Surabaya, East Java, Indonesia**, **All languages**, **Google**, **October 2025–September 2026**. Estimates are combined across the two selected locations, not a keyword-by-city split and not current live search logs.

Added eight comparison terms to this research plan only: perawatan kapal, ship maintenance, retrofit kapal, ship retrofit, retrofit AMS kapal, ship automation retrofit, upgrade sistem kapal, marine automation retrofit. The UI confirmed eight added, with 28 research keywords total. Exact-match notation was supplied; the historical table does not show a match-type column, so do not claim an independently verified saved match type. Historical volume is for the keyword and close variants regardless of the supplied match notation.

| Keyword | UI average monthly search range |
| --- | --- |
| bengkel kapal | 10–100 |
| jasa perbaikan kapal | 10–100 |
| perawatan kapal | 10–100 |
| perbaikan kapal | 10–100 |
| perbaikan mesin kapal | 10–100 |
| ship maintenance | 10–100 |
| ship repair | 10–100 |
| ship retrofit | 10–100 |
| marine services | 10–100 |
| marine electrician near me | 10–100 |
| marine electrical service | 0–10 |
| marine automation retrofit | Not reported (dash) |
| marine electrical repair | Not reported (dash) |
| marine engine control repair | Not reported (dash) |
| perbaikan panel kapal | Not reported (dash) |
| retrofit AMS kapal | Not reported (dash) |
| retrofit kapal | Not reported (dash) |
| service alarm kapal | Not reported (dash) |
| service AMS kapal | Not reported (dash) |
| service elektrikal kapal | Not reported (dash) |
| service genset kapal | Not reported (dash) |
| service kontrol genset kapal | Not reported (dash) |
| service mesin kapal | Not reported (dash) |
| service PLC kapal | Not reported (dash) |
| ship automation retrofit | Not reported (dash) |
| ship generator repair | Not reported (dash) |
| sinkronisasi genset kapal | Not reported (dash) |
| upgrade sistem kapal | Not reported (dash) |

No term had a top-of-page bid range in the inspected table. Missing values do not mean no searches or no buyers. Broad ship-repair/maintenance/retrofit and marine-services terms may include hull, docking, propulsion or other work beyond the specific electrical/control service groups. Marine electrician near me may include leisure vessels. A reported range establishes neither qualified demand nor likely enquiry quality.

## Evidence and interpretation

Downloaded the historical metrics CSV through the plan menu to `D:/Download/Keyword Stats 2026-11-04 at 17_59_41.csv`, then preserved the original bytes at `.qa/ads-search-2026-11-04/keyword-planner-original.csv`. It is UTF-16 tab-delimited despite its .csv suffix. Parsed and verified 28 keyword rows. Screenshot: `.qa/ads-search-2026-11-04/keyword-planner.jpg`. These evidence files are outside the public website and ignored by Git.

The export represents the UI's 10–100 buckets as 50.0, and 0–10 as 0.0. Report the directly observed ranges, not those numbers as exact measured demand. Location segmentation summary rows in the export are not distinct keywords, visitors or reliable additive market size; do not present their totals as unique regional searches. Do not sum overlapping keyword/close-variant buckets.

Both Indonesian and English terms have reported demand. The data does **not** justify declaring Indonesian the winner, or ship wording universally stronger than marine wording. Earlier Indonesian-first advice was editorial judgment; this lookup does not establish a performance advantage. Retain both language variants as candidates and use service fit plus eventual qualified enquiries to decide. Keep retrofit wording in relevant ads even where a narrow term has no reported volume.

Google documentation for interpreting rounded historical volumes: [Keyword Planner metrics](https://support.google.com/google-ads/answer/3022575?hl=en). Actual organic queries require Search Console verification/data; its standard query geography remains country-level. Paid search terms require a separately authorised campaign and sufficient reportable traffic. No Ads launch occurred and the approved test budget was not changed.

## Google Trends follow-up

Owner asked whether search-word trends are available. Checked [Google Trends: perbaikan kapal, East Java, past year](https://trends.google.com/explore?q=perbaikan%20kapal&date=today%2012-m&geo=ID-JI) on 4 November 2026. Search term, All Categories, Web Search. The location picker exposed Indonesia → East Java; searching Surabaya directly in its top-level picker returned no results. This alone does not establish that city-level Trends data is universally unavailable.

The East Java page explicitly says “Regional breakdown unavailable for this location.” It displays a recent increase and a Breakout >5,000% versus preceding year badge. Its plotted earlier weeks from November 2025 through mid-October 2026 mostly show 0, followed by index 49 for 18–25 October and 100 for 25 October–1 November. The 1–8 November point also shows 100 but is explicitly partial. These are normalised 0–100 interest scores, not counts, percentages of buyers or enquiries. Do not convert the dramatic growth badge into a market-size or sales forecast when the base is so sparse.

The national page also loaded, but its movement must not be substituted for a Surabaya/Gresik trend. No populated related/rising query list was observed in the East Java view. No comparisons for other ship-service terms were completed in this follow-up, so no multi-keyword trend ranking is claimed.

Google Trends provides sampled, normalised search interest and may show low-volume terms as zero. Google notes that statistical noise is most noticeable for low/no-interest queries. [Google Trends data FAQ](https://support.google.com/trends/answer/4365533?topic=13975), [related/rising queries](https://support.google.com/trends/answer/4355000?hl=en). The practical result is that trends exist, but this observation does not establish a robust trend specifically for Surabaya and Gresik. Ads remain unlaunched.
