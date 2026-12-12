"""Install an imagegen result without modifying its original output."""
import json,sys
from pathlib import Path
from PIL import Image,ImageOps
ROOT=Path(__file__).resolve().parents[1]
id,generated=sys.argv[1:]
assert id.startswith('fragrance-a') and id.removeprefix('fragrance-a').isdigit()
with Image.open(generated) as image:
 image=ImageOps.contain(image.convert('RGB'),(1000,1333))
 image.save(ROOT/'dist/assets/catalog/studio'/f'{id}.webp',format='WEBP',quality=90,method=6)
# One append-only journal line per import avoids overlapping manifest updates.
with (ROOT/'catalog/fragrance-generation-journal.jsonl').open('a') as out:
 out.write(json.dumps(dict(id=id,generated=generated,asset=f'dist/assets/catalog/studio/{id}.webp',tool='built-in image_gen'))+'\n')
print(id+' installed')
