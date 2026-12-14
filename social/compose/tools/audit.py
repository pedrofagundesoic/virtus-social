"""Auditoria do site: texto e print de cada página (computador e celular), CSVs e erros. Saída em ./aud/"""
from common import *
from playwright.sync_api import sync_playwright
os.makedirs('aud', exist_ok=True)
with sync_playwright() as pw:
    b = pw.chromium.launch(); ctx = b.new_context(viewport={'width': 1440, 'height': 900}, locale='pt-BR'); p = login(ctx); go(p, '/carteira')
    links = sorted({h for h in (a.get_attribute('href') for a in p.query_selector_all('a')) if h and h.startswith('/') and not h.startswith(('/ativo', '/adicionar')) and h != '/' and '?' not in h and '#' not in h})
    at = {a.inner_text(): a.get_attribute('href') for a in p.query_selector_all('a[href^="/ativo/"]')}
    pages = [(h.strip('/').split('/')[0], h) for h in links] + [(t, h) for t in ('PETR4', 'BBSE3', 'TAEE11', 'ITSA4') for k, h in at.items() if t in k.split('\n')][:8]
    print([n for n, _ in pages]); ctx.close()
    for pre, w, h, mob in [('d', 1440, 900, False), ('m', 390, 844, True)]:
        ctx = b.new_context(viewport={'width': w, 'height': h}, locale='pt-BR', storage_state=STATE, is_mobile=mob, accept_downloads=True); p = ctx.new_page(); errs = []
        p.on('response', lambda r: errs.append((r.status, r.url[:100])) if r.status >= 400 else None)
        p.on('console', lambda m: errs.append(m.text[:120]) if m.type == 'error' else None)
        for n, u in pages:
            go(p, u, 2500); p.screenshot(path=f'aud/{pre}_{n}.png', full_page=True); open(f'aud/{pre}_{n}.txt', 'w', encoding='utf-8').write(p.inner_text('body'))
        if pre == 'd':
            go(p, '/conta', 1500)
            for t in ('Posições', 'Lançamentos (ordens)', 'Proventos recebidos'):
                with p.expect_download() as d: p.click(f'text={t} · CSV')
                d.value.save_as(f'aud/{t.split(" ")[0]}.csv')
        print(pre, 'erros', errs[:10]); ctx.close()
    b.close()
