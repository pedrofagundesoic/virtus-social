"""Testa o link da bio do Instagram. Rodar no início de toda sessão de posts:  py -3.12 check-link.py
Confere: (1) o link curto redireciona para o destino exato, com os UTMs; (2) a página abre (200) e é a do Virtus;
(3) a página ainda anuncia a oferta usada nos posts; (4) o link que está na bio de verdade (só leitura, se houver token local).
Sai com código 1 se algo estiver errado."""
import json, os, pathlib, sys, urllib.error, urllib.parse, urllib.request

SHORT = 'https://is.gd/virtusapp'
DEST = 'https://www.virtusapp.com.br/?utm_source=instagram&utm_medium=social&utm_campaign=link_na_bio'
OFFER = '14 dias grátis'   # texto da página inicial que sustenta o "Teste grátis por 14 dias" dos posts
UA = {'User-Agent': 'Mozilla/5.0'}
sys.stdout.reconfigure(encoding='utf-8')
bad = []


def check(ok, msg):
    print('OK  ' if ok else 'ERRO', msg)
    if not ok: bad.append(msg)


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k): return None


try:
    urllib.request.build_opener(NoRedirect).open(urllib.request.Request(SHORT, headers=UA), timeout=30)
    check(False, f'{SHORT} não redirecionou (pode ser página de aviso do encurtador)')
except urllib.error.HTTPError as e:
    loc = e.headers.get('Location', '')
    check(e.code in (301, 302, 307, 308) and loc == DEST, f'{SHORT} -> {e.code} {loc}')
except Exception as e:
    check(False, f'{SHORT}: {e}')

try:
    r = urllib.request.urlopen(urllib.request.Request(SHORT, headers=UA), timeout=30); html = r.read().decode('utf-8', 'replace')
    check(r.status == 200 and r.geturl() == DEST, f'página final {r.status} {r.geturl()}')
    check('Virtus' in html, 'a página é a do Virtus')
    check(OFFER.lower() in html.lower(), f'a página anuncia "{OFFER}"')
except Exception as e:
    check(False, f'página final: {e}')

env = {}
f = pathlib.Path(os.environ.get('USERPROFILE', '~')).expanduser() / '.social.env'
if f.exists():
    for line in f.read_text(encoding='utf-8-sig').splitlines():
        if '=' in line and not line.lstrip().startswith('#'):
            k, v = line.split('=', 1); env[k.strip()] = v.split(' #')[0].strip().strip('"\'')
if env.get('IG_USER_ID') and env.get('FB_PAGE_TOKEN'):
    try:
        q = urllib.parse.urlencode({'fields': 'biography,website', 'access_token': env['FB_PAGE_TOKEN']})
        d = json.load(urllib.request.urlopen(f"https://graph.facebook.com/v21.0/{env['IG_USER_ID']}?{q}", timeout=30))
        site, bio = d.get('website', ''), d.get('biography', '')
        check(site.rstrip('/') in (SHORT, SHORT.replace('https://', 'http://'), DEST), f'link na bio: {site or "(vazio)"}')
        check('conta grátis' not in bio.lower() and 'conta gratuita' not in bio.lower(), 'bio sem a oferta antiga: ' + bio.replace('\n', ' | '))
    except Exception as e:
        print('aviso: não deu para ler a bio pela API:', type(e).__name__)   # sem detalhes: a URL tem o token

print('\nLINK COM PROBLEMA: não publicar a fila antes de resolver.' if bad else '\nLink da bio conferido.')
sys.exit(1 if bad else 0)
