"""Folha com os PNGs de out/ para revisão: py tools/sheet.py saida.png slug1 slug2 ..."""
import pathlib, sys
from PIL import Image
O = pathlib.Path(__file__).parent.parent / 'out'; L = sys.argv[2:]
s = Image.new('RGB', (4 * 550, 685 * ((len(L) + 3) // 4)), 'white')
for i, k in enumerate(L): s.paste(Image.open(O / f'{k}.png').convert('RGB').resize((540, 675)), (i % 4 * 550, i // 4 * 685))
s.save(sys.argv[1])
