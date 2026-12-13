"""Prepare local, paused Google Ads content from the reviewed ship-service copy."""
from pathlib import Path
import csv
import json
import re

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'docs' / 'ads' / 'ship-services-2026-10-27'
OUT.mkdir(parents=True, exist_ok=True)
text = (ROOT / 'docs/SHIP-SERVICE-AD-COPY-2026-10-26.md').read_text(encoding='utf-8')
campaign = 'ARAYA | Ship Services | Surabaya-Gresik | DRAFT'
groups = {
    'Electrical & automation': ('01 Elektrikal & Otomasi Kapal', 'elektrikal', ['service elektrikal kapal','perbaikan panel kapal','service plc kapal','retrofit otomasi kapal']),
    'Alarms & monitoring': ('02 Alarm & Monitoring Kapal', 'alarm-ams', ['service ams kapal','service alarm kapal','perbaikan sensor kapal','retrofit ams kapal']),
    'Engine & generator controls': ('03 Kontrol Mesin & Genset Kapal', 'mesin-genset', ['service kontrol genset kapal','sinkronisasi genset kapal','load sharing genset kapal','retrofit kontrol genset kapal']),
}
ads = []
for block in text.split('\n### ')[1:]:
    heading = block.splitlines()[0]
    group, language = heading.rsplit(' — ', 1)
    if group not in groups or language != 'ID':
        continue
    url = re.search(r'Final URL: (\S+)', block).group(1)
    assets = re.findall(r'^\| (.*?) \| (\d+) \|$', block, re.M)
    assert len(assets) == 11
    headlines = [value for value, _ in assets[:8]]
    descriptions = [value for value, _ in assets[8:]]
    assert all(len(value) == int(count) for value, count in assets)
    assert all(len(value) <= 30 for value in headlines)
    assert all(len(value) <= 90 for value in descriptions)
    ads.append(dict(group=groups[group][0], language=language, final_url=url,
                    headlines=headlines, descriptions=descriptions,
                    path1='layanan-kapal', path2=groups[group][1], status='Paused'))
assert len(ads) == 3 and len({ad['group'] for ad in ads}) == 3

def write_csv(name, fields, rows):
    with (OUT / name).open('w', newline='', encoding='utf-8-sig') as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

ad_fields = ['Campaign','Ad Group','Ad type','Status','Final URL','Path 1','Path 2'] + [f'Headline {i}' for i in range(1,16)] + [f'Description {i}' for i in range(1,5)]
ad_rows = []
for ad in ads:
    row = dict(Campaign=campaign, **{'Ad Group':ad['group'],'Ad type':'Responsive search ad','Status':'Paused','Final URL':ad['final_url'],'Path 1':ad['path1'],'Path 2':ad['path2']})
    row.update({f'Headline {i}':value for i,value in enumerate(ad['headlines'],1)})
    row.update({f'Description {i}':value for i,value in enumerate(ad['descriptions'],1)})
    ad_rows.append(row)
write_csv('responsive-search-ads.csv', ad_fields, ad_rows)
keyword_rows = [dict(Campaign=campaign, **{'Ad Group':group,'Keyword':keyword,'Match type':match,'Status':'Paused'}) for group,_,keywords in groups.values() for keyword in keywords for match in ('Exact','Phrase')]
write_csv('keywords.csv',['Campaign','Ad Group','Keyword','Match type','Status'],keyword_rows)
write_csv('ad-groups.csv',['Campaign','Ad Group','Status'],[dict(Campaign=campaign,**{'Ad Group':group,'Status':'Paused'}) for group,_,_ in groups.values()])
negatives = ['tiket kapal','jadwal kapal','harga tiket','lowongan kerja','lowongan pelaut','marine jobs','marine engineering course','sekolah pelayaran','sewa kapal wisata','jual kapal bekas']
write_csv('campaign-negatives.csv',['Campaign','Keyword','Match type'],[dict(Campaign=campaign,Keyword=value,**{'Match type':'Negative phrase'}) for value in negatives])
(OUT/'ad-content.json').write_text(json.dumps(dict(campaign=campaign,approval='Preparation only; owner selected Rp100,000 total for seven days; no launch approval',ads=ads),ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(f'Validated: {len(ads)} ads, {len(keyword_rows)} positive keywords, {len(negatives)} negative candidates, 3 paused ad groups.')
print('Local content package only; not imported, policy-reviewed or posted in Google Ads Editor.')
