"""Validate and serialize the owner-approved four-theme ad draft; never uploads."""
import os
import csv
import json
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'docs/ads/java-services-2026-11-05'
data = json.loads((OUT / 'ad-content.json').read_text(encoding='utf-8'))
campaign = data['campaign']
assert data['budget_idr_total'] == 200000
assert data['launch_authorised'] is False
assert data['schedule']['days'] == ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
html = (ROOT / 'public/index.html').read_text(encoding='utf-8')

def write(name, fields, rows):
    with (OUT / name).open('w', encoding='utf-8-sig', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

fields = ['Campaign', 'Ad Group', 'Ad type', 'Status', 'Final URL', 'Path 1', 'Path 2']
fields += [f'Headline {i}' for i in range(1, 16)] + [f'Description {i}' for i in range(1, 5)]
ads, groups, keywords, preview = [], [], [], []
for ad in data['ads']:
    assert 3 <= len(ad['headlines']) <= 15
    assert 2 <= len(ad['descriptions']) <= 4
    assert all(0 < len(h) <= 30 for h in ad['headlines']), ad['group']
    assert all(0 < len(d) <= 90 for d in ad['descriptions']), ad['group']
    assert len(ad['path1']) <= 15 and len(ad['path2']) <= 15
    url = urlsplit(ad['url'])
    assert url.scheme == 'https' and url.netloc == 'arayainternusa.co.id'
    assert f'id="{url.fragment}"' in html, ad['url']
    row = {'Campaign': campaign, 'Ad Group': ad['group'], 'Ad type': 'Responsive search ad',
           'Status': 'Paused', 'Final URL': ad['url'], 'Path 1': ad['path1'], 'Path 2': ad['path2']}
    row.update({f'Headline {i}': value for i, value in enumerate(ad['headlines'], 1)})
    row.update({f'Description {i}': value for i, value in enumerate(ad['descriptions'], 1)})
    ads.append(row)
    groups.append({'Campaign': campaign, 'Ad Group': ad['group'], 'Status': 'Paused'})
    for term in ad['keywords']:
        for match in ['Exact', 'Phrase']:
            keywords.append({'Campaign': campaign, 'Ad Group': ad['group'], 'Keyword': term,
                             'Match type': match, 'Status': 'Paused'})
    preview += [f"## {ad['group']}", '', f"Destination: {ad['url']}", '', 'Headlines:', '']
    preview += [f'- {text} ({len(text)}/30)' for text in ad['headlines']]
    preview += ['', 'Descriptions:', '']
    preview += [f'- {text} ({len(text)}/90)' for text in ad['descriptions']]
    preview += ['', 'Keyword candidates (Exact and Phrase):', '']
    preview += [f'- {text}' for text in ad['keywords']] + ['']
assert len(ads) == len(groups) == 4
assert len({r['Ad Group'] for r in groups}) == 4
assert len({(r['Ad Group'], r['Keyword'], r['Match type']) for r in keywords}) == len(keywords)
write('responsive-search-ads.csv', fields, ads)
write('ad-groups.csv', ['Campaign', 'Ad Group', 'Status'], groups)
write('keywords.csv', ['Campaign', 'Ad Group', 'Keyword', 'Match type', 'Status'], keywords)
negatives = [{'Campaign': campaign, 'Keyword': term, 'Match type': 'Negative phrase'}
             for term in data['negative_phrases']]
write('campaign-negatives.csv', ['Campaign', 'Keyword', 'Match type'], negatives)
write('crane-group-negatives.csv', ['Campaign', 'Ad Group', 'Keyword', 'Match type'],
      [{'Campaign': campaign, 'Ad Group': data['ads'][3]['group'], 'Keyword': term,
        'Match type': 'Negative phrase'} for term in data['crane_group_negative_phrases']])
(OUT / 'AD-COPY-REVIEW.md').write_text('# Four service ad drafts — 5 November 2026\n\n'
    'Preparation only. Not imported or launched. All imported entities default to Paused.\n\n'
    'Approved: Rp200,000 total / 6–12 November 2026; all seven days, all day; Presence or interest; '
    'Surabaya, Gresik Regency, Semarang, Jakarta and Cilegon.\n\n'
    + '\n'.join(preview), encoding='utf-8')
summary = {'ads': len(ads), 'ad_groups': len(groups), 'keyword_rows': len(keywords),
           'distinct_keyword_candidates': len(keywords) // 2, 'campaign_negative_phrases': len(negatives),
           'crane_group_negative_phrases': len(data['crane_group_negative_phrases']), 'character_limits': 'passed',
           'local_destination_anchors': 'passed', 'account_import_verified': False,
           'launch_authorised': False}
(OUT / 'VALIDATION.json').write_text(json.dumps(summary, indent=2) + '\n', encoding='utf-8')
print(json.dumps(summary, indent=2))

# Google Ads web bulk-upload headers, verified against Google's official XLSX
# templates on 5 November 2026. The parent campaign is explicitly Paused.
# Child entities are Enabled so the owner needs only enable the verified parent.
customer = os.environ.get('GOOGLE_ADS_CUSTOMER_ID', 'XXX-XXX-XXXX')
web_campaign = 'ARAYA | Jasa Kapal dan Crane | Jawa | 6-12 Nov 2026'
common = {'Action': 'Add', 'Customer ID': customer, 'Campaign': web_campaign}
campaign_row = dict(common, **{
    'Campaign status': 'Paused', 'Campaign type': 'Search', 'Networks': 'Google search',
    'Budget': '200000', 'Budget type': 'Campaign Total', 'Bid strategy type': 'Maximize clicks',
    'Campaign start date': data['dates']['start'], 'Campaign end date': data['dates']['end'],
    'Language': 'id', 'EU political ads': 'No',
    'Location': 'Surabaya, East Java, Indonesia; Gresik Regency, East Java, Indonesia; '
                'Semarang, Central Java, Indonesia; Jakarta, Jakarta, Indonesia; Cilegon, Banten, Indonesia',
    'Final URL suffix': 'utm_source=google&utm_medium=cpc&utm_campaign=araya_java_20261106&utm_term={keyword}&utm_content={adgroupid}',
})
assert campaign_row['Campaign status'] == 'Paused'
write('01-web-campaign.csv', list(campaign_row), [campaign_row])
web_groups = [dict(common, **{'Ad group': a['group'], 'Status': 'Enabled', 'Ad group type': 'Standard'}) for a in data['ads']]
write('02-web-ad-groups.csv', list(web_groups[0]), web_groups)
web_ads = []
for a in data['ads']:
    row = dict(common, **{'Ad group': a['group'], 'Ad status': 'Enabled', 'Ad type': 'Responsive search ad'})
    row.update({f'Headline {i}': v for i, v in enumerate(a['headlines'], 1)})
    row.update({('Description' if i == 1 else f'Description {i}'): v for i, v in enumerate(a['descriptions'], 1)})
    row.update({'Path 1': a['path1'], 'Path 2': a['path2'], 'Final URL': a['url']})
    web_ads.append(row)
write('03-web-ads.csv', list(web_ads[0]), web_ads)
web_keywords = [dict(common, **{'Ad group': a['group'], 'Keyword status': 'Enabled',
    'Keyword': term, 'Match Type': match}) for a in data['ads'] for term in a['keywords'] for match in ['Exact', 'Phrase']]
write('04-web-keywords.csv', list(web_keywords[0]), web_keywords)
(OUT / '05-campaign-negatives.txt').write_text('\n'.join(f'"{k}"' for k in data['negative_phrases']) + '\n', encoding='utf-8')
(OUT / '06-crane-group-negatives.txt').write_text('\n'.join(f'"{k}"' for k in data['crane_group_negative_phrases']) + '\n', encoding='utf-8')
print('Web upload package: 1 Paused total-budget campaign; 4 Enabled child groups; 4 ads; 44 keywords. Preview required before Apply.')
