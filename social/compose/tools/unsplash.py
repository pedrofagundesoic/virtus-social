"""Busca e baixa fotos gratuitas do Unsplash (navegador visível). Não repete as de credits.json.
  py unsplash.py busca termo-um termo-dois     -> sheet0.png... com os IDs + cands.json
  py unsplash.py baixa ID1 ID2                 -> photos/<ID>.jpg + autor"""
import concurrent.futures as cf, json, os, re, sys, urllib.request
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright
PHO = 'C:/dev/Virtus/social/compose/photos/'
JS = '''()=>[...document.querySelectorAll('a[href*="/download?force=true"]')].map(a=>{let f=a.closest('figure')||a.parentElement.parentElement.parentElement.parentElement;
 const i=[...f.querySelectorAll('img')].find(i=>i.src.includes('images.unsplash.com/photo'));return {id:a.href.split('/photos/')[1].split('/')[0],img:i&&i.src}})'''
cmd, args = sys.argv[1], sys.argv[2:]
with sync_playwright() as pw:
    b = pw.chromium.launch(headless=False); p = b.new_page(viewport={'width': 1400, 'height': 1000})
    if cmd == 'busca':
        used = set(json.load(open(PHO + 'credits.json', encoding='utf-8'))); d = {}
        for q in args:
            p.goto(f'https://unsplash.com/s/photos/{q}?license=free', wait_until='domcontentloaded'); p.wait_for_timeout(5000)
            for _ in range(5): p.mouse.wheel(0, 2500); p.wait_for_timeout(1200)
            for r in p.evaluate(JS):
                if r['img'] and r['id'] not in used: d.setdefault(r['id'], r['img'])
        json.dump(d, open('cands.json', 'w')); os.makedirs('thumbs', exist_ok=True)
        with cf.ThreadPoolExecutor(12) as ex: list(ex.map(lambda k: urllib.request.urlretrieve(re.sub(r'([?&])w=\d+', r'\1w=300', d[k]), f'thumbs/{k}.jpg'), d))
        keys = list(d)
        for s in range(0, len(keys), 30):
            sh = Image.new('RGB', (1500, 1250), 'white'); dr = ImageDraw.Draw(sh)
            for i, k in enumerate(keys[s:s + 30]):
                im = Image.open(f'thumbs/{k}.jpg').convert('RGB'); im.thumbnail((244, 224)); x, y = i % 6 * 250, i // 6 * 250
                sh.paste(im, (x, y)); dr.text((x + 4, y + 230), f'{s + i}: {k}', fill='black')
            sh.save(f'sheet{s // 30}.png')
        print(len(keys), 'fotos')
    else:   # aceita número da folha ou ID
        d = json.load(open('cands.json')); keys = list(d)
        for a in args:
            k = keys[int(a)] if a.isdigit() else a
            p.goto(f'https://unsplash.com/photos/{k}', wait_until='domcontentloaded'); p.wait_for_timeout(3500)
            desc = p.evaluate("()=>{const m=document.querySelector('meta[name=description]');return m?m.content:''}")
            urllib.request.urlretrieve(d[k].split('?')[0] + '?w=3000&q=85&fm=jpg', PHO + k + '.jpg'); print(k, Image.open(PHO + k + '.jpg').size, desc[-70:])
    b.close()
