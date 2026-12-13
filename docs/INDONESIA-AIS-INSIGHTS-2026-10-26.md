# Indonesia-wide AIS snapshot: ship-service insights

Snapshot: **26 October 2026, 21:50 WIB** (14:50:24 UTC). Latest-known vessel positions for vessels heard between 21:20 and 21:50 WIB. This is a fixed public-feed snapshot, not a live-updating dashboard or a census of every vessel physically present.

The owner chose public data with gaps clearly shown, then requested insights only and cancelled the map. No map is a deliverable. No advertising settings, campaigns, website files or deployments were changed.

## What the evidence supports

Surabaya–Gresik/Madura Strait has the largest observed commercial-vessel concentration among the extracted 25 km comparison circles. Merak–Cilegon and the Musi estuary also show substantial vessel presence and explicitly reported anchoring. Taboneo has fewer observed vessels but a much higher anchored share. Samarinda and Barito have large tug populations, so an anchor-only view would obscure them. These are observations from one source and one time window, not proven recurring demand or advertising ROI.

## Collection and quality

- Queried 18 non-overlapping geographic rectangles, each within the documented 100-square-degree anonymous per-request cap. Collection ran 14:50:18–14:50:24 UTC. All requests succeeded; none reported truncation.
- The collection extent (90°–145°E, 15°S–10°N) contains the complete selected Indonesia boundary extent (92.0506°–141.4°E, 13.9421°S–7.7833°N). Geographic query coverage is nationwide; vessel reception coverage is not.
- Raw responses: 2,630 rows. Rejected four rows with invalid MMSIs and excluded 527 valid records outside the Indonesia analytical mask. Retained **2,099 unique vessels**.
- Used Marine Regions’ Indonesia union of land and EEZ, including archipelagic, internal and territorial waters. Including land retains river/coastal-berth reports; it is a country-selection mask, not a legal boundary determination. Checked that Taboneo, Surabaya and Balikpapan control points were inside and a Singapore-harbour control point was outside.
- Fixed 30-minute freshness window applied to every retained record; commercial records have reported ages 0.13–29.78 minutes. The source field `seen` denotes when the vessel was heard; it is not a separately verified GPS-fix timestamp.
- National focus: 1,526 vessels whose AIS types identify cargo, tankers, or tug/towing craft. Other types remain in the private reviewed export. Passenger vessels are excluded from this commercial comparison.
- 1,985 retained records are not coded Passenger, but this is not synonymous with confirmed commercial service prospects: it includes fishing, pleasure, other and unknown types. There are 143 unknown-type records.
- Standard AIS type codes do not reliably separate LNG/LPG carriers from other tankers. Do not infer LNG counts or an LNG-market recommendation from the tanker total.
- Seven commercial vessels reporting At anchor also had speed >=1 kn. Preserve the reported status while flagging this inconsistency; do not treat every status-1 report as independently confirmed stationary.

## Observed commercial fleet

| Category | Observed vessels |
| --- | ---: |
| Cargo | 481 |
| Tanker | 258 |
| Tug / towing | 787 |
| Total | 1526 |

| AIS status | Observed vessels |
| --- | ---: |
| Underway AIS | 465 |
| At anchor | 273 |
| Moored | 111 |
| Unknown status | 653 |
| Other AIS status | 24 |

Status and speed are different measurements. Of the commercial fleet, 1,028 had speed below 1 kn, 497 had speed >=1 kn and one had no speed. Of the slow vessels, 409 also had unspecified AIS navigation status. Low speed can represent anchoring, mooring, manoeuvring or other activity; do not relabel these as anchored.

## Comparable location circles

The circles are based on actual reported vessel coordinates, not official port boundaries. Candidate centres are observed vessel positions; count vessels within 25 km, select highest-count circles greedily, and require retained centres to be over 50 km apart so the selected circles do not overlap. This is a reproducible sampled-centre comparison, not an exhaustive optimiser or a port census. Place names below are approximate geographic references; the centre and radius define each count.

| Reference water area | Centre (latitude, longitude) | All cargo/tanker/tug records | AIS At anchor | Anchored share | Unknown status |
| --- | --- | ---: | ---: | ---: | ---: |
| Surabaya–Gresik / Madura Strait | -6.9947, 112.6788 | 293 | 59 | 20.1% | 127 |
| Samarinda / lower Mahakam | -0.6334, 117.2397 | 209 | 3 | 1.4% | 168 |
| Merak–Cilegon / Sunda Strait | -5.9204, 105.9975 | 146 | 39 | 26.7% | 48 |
| Musi estuary / Sungsang approaches | -2.2031, 104.9155 | 106 | 37 | 34.9% | 37 |
| Barito / Banjarmasin | -3.2053, 114.5637 | 95 | 6 | 6.3% | 68 |
| Mahakam upstream (approximate reference) | -0.2853, 116.8295 | 39 | 0 | 0.0% | 25 |
| Southern Mahakam delta (approximate reference) | -1.0068, 117.5099 | 35 | 0 | 0.0% | 27 |
| Taboneo offshore | -3.6870, 114.4375 | 33 | 26 | 78.8% | 0 |
| Semarang waters | -6.8760, 110.3926 | 27 | 3 | 11.1% | 11 |
| Tarakan approaches (approximate reference) | 3.3316, 117.8008 | 27 | 7 | 25.9% | 18 |
| Cirebon waters | -6.7057, 108.5740 | 25 | 2 | 8.0% | 14 |
| Makassar waters | -5.1315, 119.4028 | 22 | 9 | 40.9% | 6 |
| Musi River / Palembang approaches | -2.7972, 104.9216 | 22 | 3 | 13.6% | 4 |
| Sungai Pakning / Bengkalis Strait | 1.3481, 102.1843 | 18 | 8 | 44.4% | 5 |
| Western Jakarta Bay | -5.9527, 106.7733 | 15 | 3 | 20.0% | 0 |
| Jepara waters | -6.4143, 110.6979 | 14 | 3 | 21.4% | 3 |
| Northern Bengkalis Strait (approximate reference) | 1.9189, 102.1729 | 13 | 0 | 0.0% | 0 |
| Muara Pantai / Berau offshore | 1.9321, 118.1793 | 12 | 10 | 83.3% | 0 |
| Muara Berau offshore | -0.2875, 117.6874 | 11 | 9 | 81.8% | 0 |
| Rembang / Lasem waters | -6.5739, 111.4811 | 11 | 2 | 18.2% | 4 |

## Implications for Araya

1. **Surabaya–Gresik is the clearest initial mixed-fleet candidate in this snapshot:** 293 observed commercial vessels, including 121 cargo vessels, 65 tankers and 107 tugs. There were 59 explicitly reported At anchor and 37 Moored. Its proximity to Araya’s Sidoarjo office is a practical consideration, not proof of easier boarding or immediate mobilisation.
2. **Samarinda should be assessed as a tug-service market:** 188 of 209 records in its circle were tugs/towing craft. Only three reported At anchor, but 168 vessels had unspecified status. Across the entire observed tug fleet, 562 of 787 (71.4%) lacked a usable status. Anchored-only targeting would miss much of this visible fleet.
3. **Merak–Cilegon is a substantial mixed-fleet candidate:** 146 observed vessels, 39 At anchor, with 44 cargo, 37 tanker and 65 tug/towing records. This supports investigating ship-service demand near the industrial/Sunda Strait operating area; it does not include passenger ferries in these counts.
4. **Outer Musi/Sungsang merits investigation:** 106 observed vessels, including 37 At anchor and 66 tugs/towing craft. This is a physical operating-water cluster rather than a Palembang-office proxy.
5. **Separate Barito from Taboneo:** the Barito/Banjarmasin circle had 95 records, including 75 tugs and six At anchor. The separate Taboneo offshore circle had 33 records, 26 of them At anchor (78.8%). The former suggests fleet-support enquiries; the latter suggests an anchorage-focused cargo-vessel opportunity. Boarding permission, agency arrangements and actual repair needs remain unmeasured.
6. **Do not infer weak eastern markets:** only two commercial records in this feed lay east of 120°E. The dataset does not support ranking Maluku, Papua, LNG terminals or the full Sulawesi/Nusa Tenggara region against western clusters. Sparse/missing feed observations are not actual vessel absence.
7. **No spend allocation is supported yet:** compare recurring observations, search demand, mobilisation and enquiry quality before choosing campaign budget or declaring a winning region. The present snapshot supports a shortlist, not an ROI forecast.

## Source concentration and missing coverage

1,453 of 1,526 commercial records came through AISHub attribution (95.2%); 57 came through an attributed station and 16 through AISstream. This is not an independently complete satellite-AIS inventory. Broad geographic collection cannot repair a receiver/feed coverage gap. Batam, Dumai, Jakarta, Balikpapan and eastern regions must not be called commercially unimportant because their observed counts are lower here.

## Provenance and reproducibility

- [Open Waters API documentation](https://openwaters.io/api/ais/): documented public area queries and last-seen semantics. Credit: **Open Waters AIS (https://openwaters.io/ais/); AISHub (https://www.aishub.net); aisstream.io; contributing stations**.
- [Marine Regions WFS](https://www.marineregions.org/webservices.php) and [boundary methodology](https://www.marineregions.org/eezmethodology.php): country mask (`eez_land`, sovereign1 = Indonesia).
- [USCG AIS Class A report definitions](https://www.navcen.uscg.gov/ais-class-a-reports): At anchor = 1, Moored = 5; preserve unknown status.
- Private working folder: `C:/Users/hakim/codex/araya-work/research/indonesia-ais-2026-10-26/`. Raw responses, retrieval times, request URLs and SHA-256 hashes are in `raw/` and `collection-manifest.json`.
- Reproducible analysis: `analyze.py`; exact reviewed records: `reviewed-vessels.csv` and `reviewed-vessels.json`; results: `analysis.json`. The prior sea-only mask result is retained as `analysis-eez-only.json`; adding land retained river/coastal records and changed the commercial denominator from 1,341 to 1,526. The final figures use 1,526 consistently.
- Raw vessel data and dependencies remain outside the website repository/public deployment. This document contains derived research only and has not been pushed.
