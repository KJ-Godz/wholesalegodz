"""Document every fragrance entry and every supplied screenshot for client review."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
records=json.loads((ROOT/'catalog/fragrance-products.json').read_text())
sources=json.loads((ROOT/'catalog/fragrance-sources.json').read_text())
def amount(value):return f'${value:,.2f}' if value is not None else 'PRICE ON REQUEST'
lines=['WHOLESALE GODS — FRAGRANCE INVENTORY AND CLIENT PRICE REVIEW','Prepared: December 12, 2026','Currency: USD','',
'143 entries were identified from the 73 supplied screenshots. Repeated views share a record; distinct or uncertain versions retain their A-number.',
'These are reference prices for client review, not confirmed wholesale costs. No quantity discounts have been invented.',
'Supplied exact amounts are retained. Approximate amounts remain estimates. For supplied ranges, both low and midpoint choices are recorded; midpoint is provisional.',
'Where identifiable, missing prices are researched against the exact stated size and concentration; URLs and the check date are retained.',
'Unmatched editions, unknown capacities, gift-set prices for single bottles and ambiguous products remain flagged.',
'Images are generated studio edits for presentation; compare original references for exact bottle and label details.',
'The supplied screenshots include two men’s Polo bottles and one Baby Dior reference; these are classified separately from women’s/unisex stock.',
'','ENTRY LIST','A-number(s) | Product | Size reference | USD price | Basis | Price source / research | Image asset | Review notes']
for r in records:
 size=f"{r['sizeMl']} mL" if r.get('sizeMl') else (f"Size to confirm (priced reference: {r['referenceSizeMl']} mL)" if r.get('referenceSizeMl') else 'Size to confirm')
 basis=r.get('priceBasis','supplied-reference') if r.get('price') is not None else 'Unmatched / price missing'
 source=r.get('priceUrl',r.get('priceSource',r['file']))
 note=r.get('priceNote','')
 if r.get('priceUrl'):note+=' Research checked December 12, 2026; '+('reference retail amount.' if r['price'] is not None else 'no matching quote confirmed.')
 if r.get('price') is None:note+=' Exact size, edition, set contents or matching price needs confirmation.'
 if r.get('imageReferenceUrl'):note+=' Blank supplied photo replaced with a retailer bottle reference: '+r['imageReferenceUrl']
 lines.append(' | '.join([','.join(r['supplierRefs']),r['name'],size,amount(r['price']),basis,source,r['image'],note.strip()]))
lines+=['','RANGE OPTIONS FOR CLIENT SELECTION',
'A62 Tom Ford Bitter Peach: low $265.00; midpoint $335.00; supplied range $265–$405 (size-dependent, 50 mL reference needs matching).',
'A189 Lattafa Yara 100 mL: low $25.00; midpoint $35.00; supplied range $25–$45.',
'','ALL SUPPLIED SCREENSHOTS','Filename | Source number | Linked entries']
for s in sources:
 if s.get('sourceType')=='retailer-reference':continue
 refs=[','.join(r['supplierRefs']) for r in records if r['id'] in s['productIds']]
 lines.append(s['file']+' | '+str(s['number'])+' | '+('; '.join(refs) or 'Text-only reference; no additional identifiable bottle'))
lines+=['','REFERENCES MENTIONED WITHOUT A COMPLETE PRODUCT IMAGE',
'A1 Baccarat four-piece gift set and A6 MFK OUD are mentioned in text only; no usable set/bottle image, exact configuration or price was supplied.',
'A79 YSL four-piece gift set is mentioned in text without a usable complete image or confirmed contents.',
'A232 is mentioned only as a possible duplicate of A243 Libre Le Parfum; it is retained as a note, not invented as another product.',
'Exclusion lists mention other A-numbers without images. These have not been fabricated as products.',
'A266 screenshot $345 price belongs to a 50 mL + 7.5 mL travel gift set, not the pictured single bottle.',
'','COUNTS',f"Entries: {len(records)}",f"With prices: {sum(r['price'] is not None for r in records)}",f"Awaiting prices: {sum(r['price'] is None for r in records)}",f"Supplied screenshots accounted for: {sum(s.get('sourceType')!='retailer-reference' for s in sources)}"]
(ROOT/'docs/fragrance/fragrance-inventory-price-list.txt').write_text('\n'.join(lines)+'\n')
print('Fragrance inventory list regenerated.')
