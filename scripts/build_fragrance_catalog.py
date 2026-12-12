"""Add individually generated fragrance records while preserving existing WG references."""
from pathlib import Path
import json,shutil,re
ROOT=Path(__file__).resolve().parents[1]
def build_fragrances(products):
 records=json.loads((ROOT/'catalog/fragrance-products.json').read_text())
 sources=json.loads((ROOT/'catalog/fragrance-sources.json').read_text())
 reference={r['number']:r for r in sources}
 missing=[r['image'] for r in records if not (ROOT/'dist'/r['image']).exists()]
 if missing:raise RuntimeError(f'{len(missing)} generated fragrance images remain missing: '+', '.join(missing[:5]))
 (ROOT/'dist/assets/catalog/fragrance/source').mkdir(parents=True,exist_ok=True)
 for s in sources:
  destination=ROOT/s['local']
  if not destination.exists():shutil.copy2(ROOT/s['original'] if s.get('original') else Path('/Users/lucascristino/Downloads')/s['file'],destination)
 assert len({r['id'] for r in records})==len(records), 'Duplicate fragrance IDs'
 for r in records:
  if r.get('price') is not None:assert r['price']>0 and round(r['price'],2)==r['price']
 for i,r in enumerate(records,142):
  source=reference[r['sourceNumber']]
  name=re.sub(r'\s+', ' ', r['name'].replace('Variant Reference','Variant Unconfirmed').replace('Edition Reference','Edition Unconfirmed').replace(' — Reference','').replace(' Reference','')).strip()
  detail='Individual studio image prepared from a supplied fragrance photograph. Compare the original screenshot for the exact bottle, label and edition. '
  if r.get('sizeMl'):detail+=f"Size shown: {r['sizeMl']} mL. "
  if r.get('identityNote'):detail+=r['identityNote']+' '
  elif 'Reference' in r['name'] or 'Unconfirmed' in r['name']:detail+='The exact fragrance edition or concentration needs confirmation. '
  detail=detail.replace('price reference','price').replace('reference price','price').replace('reference label','label').replace('reference is','price is')
  detail=re.sub(r'\breference\b','image',detail,flags=re.IGNORECASE)
  detail+='Stock, bottle size and final quote require confirmation.'
  p=dict(id=r['id'],name=name,brand=r['brand'],supplierRefs=r['supplierRefs'],color=f"{r['sizeMl']} mL" if r.get('sizeMl') else 'Size to confirm',swatch='#b6a785',family='Fragrance sets' if 'Set' in r['name'] else 'Fragrances',category='Fragrance',department=r['department'],departments=['men','women'] if r['department']=='unisex' else [r['department']],ref=f'WG-{i:03}',image=r['image'],sourceImage=source['local'].removeprefix('dist/'),sourceName=source['file'],sourceNumber=source['number'],sourceNumbers=r['sourceNumbers'],sourcePhotos=[dict(image=reference[n]['local'].removeprefix('dist/'),number=n,name=reference[n]['file']) for n in [r['sourceNumber'],*filter(lambda n:n!=r['sourceNumber'],r['sourceNumbers'])]],photoStatus='Studio edit',referenceOnly=False,detail=detail,batch='2026-12-12')
  if r.get('price') is not None:
   p['pricing']=dict(currency='USD',unitPrice=r['price'],source=r.get('priceSource',r['file']),basis=r.get('priceBasis','supplied-reference'),note=r.get('priceNote','Supplied retail reference; provisional website price for client review. No bulk discount supplied.'))
   if r.get('priceUrl'):p['pricing']['url']=r['priceUrl']
  products.append(p)
  r['status']='generated'
 for s in sources:
  s['productIds']=[p['id'] for p in products if s['number'] in p.get('sourceNumbers',[])]
  s['status']='Individual pieces prepared' if any(r['sourceNumber']==s['number'] for r in records) else 'Duplicate / supporting view'
  s['note']='Supplied fragrance screenshot. Individual bottles or sets have generated studio views; text-only and repeated references are linked for comparison.'
  if s.get('sourceType')=='retailer-reference':s['note']='Retailer bottle reference for Angels’ Share, replacing a blank supplied product image. '+s['url']
 (ROOT/'catalog/fragrance-products.json').write_text(json.dumps(records,indent=2,ensure_ascii=False)+'\n')
 return sources
