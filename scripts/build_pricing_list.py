"""Generate the client pricing list from the same records used by the website."""
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[1]
products=json.loads((ROOT/'catalog/products.json').read_text())
options=json.loads((ROOT/'catalog/price-options.json').read_text())
def usd(n):return f'${n:,.2f}'
lines=['WHOLESALE GODS — CLIENT PRICING REVIEW','Prepared: December 12, 2026','Currency: USD','',
'POLICY',
'Exact supplied 1–9 / 10+ unit prices take priority over earlier estimates.',
'Price breaks apply per product/color, not the combined bag quantity.',
'Color variants inherit their style price unless a separate instruction is supplied.',
'Range options show new-resale values where available, rather than original retail or used prices.',
'Midpoint is the provisional website choice for an estimate; the client can choose the low end.',
'No bulk discount is invented for an estimate. Sources are supplied screenshots, not independently verified market prices.',
'The original supplied images remain unchanged in Downloads. Automated OCR is retained separately and may contain errors.',
'','WEBSITE PRICES','Reference | Product | Color | 1–9 units | 10+ units | Source | Notes']
for p in products:
 r=p.get('pricing')
 if r:
  lines.append(' | '.join([p['ref'],p['name'],p['color'],usd(r['unitPrice']),usd(r['bulkUnitPrice']) if 'bulkUnitPrice' in r else usd(r['unitPrice'])+' (same price)',r['source'],r.get('note','')]))
lines+=['','LOW-END AND MIDPOINT OPTIONS FOR CLIENT SELECTION','Item | Low end | Midpoint | Source | Website treatment']
for o in options:lines.append(' | '.join([o['item'],usd(o['low']),usd(o['midpoint']),o['source'],o['status']]))
lines+=['','EXPLICIT PRICES FOR ITEMS NOT IN THE CURRENT CATALOG',
'Woodland camo hoodie: 1–9 $229; 10+ $159. IMG_6792.jpg / IMG_6793.jpg. Do not apply to solid-color vertical logo garments.',
'Woodland camo pants: 1–9 $149; 10+ $119. IMG_6792.jpg / IMG_6793.jpg.',
'Royal blue Vanson GORE-TEX jacket: 1–9 $529; 10+ $399. IMG_6794.jpg. Different from existing Racing Graphic Crew.',
'Royal blue Vanson GORE-TEX pants: 1–9 $329; 10+ $269. IMG_6794.jpg.',
'IMG_6036.JPEG shows navy Supremax/Umbro pants without a price; no exact product mapping.',
'IMG_6039.PNG and IMG_6040.PNG contain earlier camo suggestions; the later explicit instructions above take priority.',
'IMG_6042.PNG is a Marmot garment reference, IMG_6044.JPEG a Court 23 pink hoodie reference, IMG_6045.JPEG a Washed Pullover pink hoodie reference.',
'IMG_6774.jpg / IMG_6775.jpg mention the satin hoodie price only. A jogger is also pictured, but its own price is not specified.',
'IMG_6768.jpg green satin trouser $179/$139 is superseded by IMG_6769.jpg $139/$109.',
'','CURRENT ITEMS STILL NEEDING A PRICE','These display Price on request; no matching price was supplied.']
for p in products:
 if not p.get('pricing'):lines.append(f"{p['ref']} | {p['name']} | {p['color']}"+(' | Design reference; not sellable' if p['referenceOnly'] else ''))
priced=sum(bool(p.get('pricing')) for p in products)
lines+=['',f'Coverage: {priced} priced records; {len(products)-priced} unpriced records (including design references).']
(ROOT/'docs/pricing/client-price-list.txt').write_text('\n'.join(lines)+'\n')
print(f'Wrote client pricing list: {priced} priced, {len(products)-priced} awaiting prices.')

import runpy
if (ROOT/"catalog/fragrance-products.json").exists():runpy.run_path(str(ROOT/"scripts/build_fragrance_list.py"),run_name="__main__")
