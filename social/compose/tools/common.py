"""Ajuda para auditar e capturar o site com Playwright. Credenciais só em %USERPROFILE%\\.social.env; a sessão (state.json) fica na pasta atual:
rodar sempre de dentro do scratchpad, com PYTHONPATH apontando para esta pasta."""
import os, pathlib
for line in (pathlib.Path(os.environ['USERPROFILE']) / '.social.env').read_text(encoding='utf-8-sig').splitlines():
    if '=' in line and not line.lstrip().startswith('#'):
        k, v = line.split('=', 1); os.environ.setdefault(k.strip(), v.split(' #')[0].strip())
URL = 'https://www.virtusapp.com.br'
STATE = 'state.json'
WEB = 'C:/dev/Virtus/social/compose/screens/web/'
# esconde saudação, e-mail e nome antes de qualquer print
HIDE = '''()=>{const n=%r;for(const e of document.querySelectorAll('body *:not(script)')){const t=e.textContent.trim();if(e.children.length<=2&&(/^Olá,/.test(t)||(e.children.length===0&&(/@/.test(t)||t.toLowerCase()===n))))e.style.visibility='hidden'}}''' % os.environ.get('USERNAME', '').lower()


def login(ctx):
    p = ctx.new_page(); p.goto(URL + '/entrar'); p.wait_for_load_state('networkidle')
    p.fill('input[name=email]', os.environ['VIRTUS_DEMO_EMAIL']); p.fill('input[name=password]', os.environ['VIRTUS_DEMO_PASSWORD'])
    p.click('button:has-text("Entrar")'); p.wait_for_load_state('networkidle'); p.wait_for_timeout(2500)
    ctx.storage_state(path=STATE); return p


def go(p, path, wait=3000):
    p.goto(URL + path); p.wait_for_load_state('networkidle'); p.wait_for_timeout(wait); p.evaluate(HIDE)


def to(p, text, pad):
    p.evaluate('''([t,pad])=>{const el=[...document.querySelectorAll('body *:not(script)')].find(e=>e.children.length===0&&e.textContent.trim()===t);window.scrollTo(0,el.getBoundingClientRect().top+scrollY-pad)}''', [text, pad]); p.wait_for_timeout(900)
