# Virtus Social Autopilot — regras permanentes para o Claude Code

## O que é
1 post por dia (imagem + legenda) na Página do Facebook e no Instagram `@virtusappdividendos`, às 18:00 `America/Sao_Paulo`.
Guia completo: `C:\Users\pedro\Downloads\SOCIAL-AUTOPILOT.md`. Respostas da entrevista: `social/PROFILE.md`.
Publisher = GitHub Actions (Opção B). Fila pública = GitHub Pages (`docs/social/`).

## Regras inegociáveis
- Telas de identidade/segurança do Meta (login, checkpoints, Central de Contas, permissões, revelar App Secret): o DONO clica. O Claude descreve o clique, nunca automatiza.
- UM post por dia via API. Nunca postar em lote, nunca "recuperar" vários dias.
- Nunca inventar números, depoimentos, seguidores ou avaliações. Dados demo sempre com "Dados de amostra".
- Antes de apontar um número do app como erro, conferir na fonte oficial (BCB, B3/Yahoo, CSV exportado).
- Nada com tema IA (conteúdo, telas ou hashtags).
- Nunca recomendar compra/venda de ativo específico nem prometer rentabilidade. Preço-alvo e ranking são mostrados como recurso do app, com "Não é recomendação de investimento".
- Legendas citam só números visíveis na imagem.
- Oferta desde 14/12/2026: app pago, "Teste grátis por 14 dias" (só no plano mensal). Nunca "conta gratuita" nem selo PREMIUM.
- Headline ≤ 2 linhas, uma frase em `<em>`, letras miúdas sempre presentes.
- Screenshots reais do app (web via Playwright, Android via adb, iOS via prints das lojas). Nunca recriar telas em HTML.
- Misturar famílias `app` e `life`; rodar plataforma (iPhone / Android / web); não repetir tema na mesma semana.
- Fotos: só Unsplash License; registrar cada uma em `social/compose/photos/credits.json`.
- Aprovação: o dono aprova cada lote de PNGs ANTES do `build.py --queue`. Lote novo entra no `posts.json` com `"aguarda_aprovacao": true` (o `--queue` pula); tirar a marca só depois do ok.

## Toda sessão, primeiro
1. Ler `social/state.json` (depois de `git pull`).
2. Se `social_state.attempts ≥ 1` hoje → ler `lastError` e corrigir antes de tudo.
3. `queue.future < 3` → produzir 3–7 datados. `bank ≤ 21` → produzir evergreens até ≥ 24.
4. Nunca editar `docs/social/queue.json` à mão; sempre `build.py --queue`.
5. Antes de montar um lote, ler `social/compose/QUALIDADE.md` (falhas já publicadas e como evitar).
6. Testar o link da bio: `py -3.12 social/compose/check-link.py` (destino, UTMs, oferta no site e link que está na bio). Deu ERRO → avisar o dono antes de produzir posts.

## Toda sessão, por último
Limpar a pasta: `py -3.12 build.py --prune`, apagar `social/compose/__pycache__` e `photos/qa/`, esvaziar o scratchpad da sessão e `git gc --prune=now`. Nunca apagar o que está pendente na fila nem a memória do projeto. Dizer ao dono quanto foi liberado.

## Pipeline de reabastecimento
```powershell
cd C:\dev\Virtus\social\compose
py -3.12 build.py ; py -3.12 render.py      # HTML → PNG; abrir e revisar cada PNG; mostrar ao dono
py -3.12 build.py --queue                   # só pendentes → docs\social (PNGs já publicados saem da fila)
py -3.12 build.py --prune                   # apaga arquivos locais pesados de posts já publicados
cd C:\dev\Virtus ; git add -A ; git commit -m "social: refill" ; git push
```
Fotos com aparelho (família life, `device: inphoto`): `photo-screen.py --detect <foto> x y` (ou `--detect-green` para tela verde) sugere o quad;
`photo-screen.py <id>` compõe e avisa SOBRA DE TELA; `qa-photo.py <id>` gera a folha de cantos ampliados. Regras em `QUALIDADE.md`.
Evidência antes de "pronto": `curl.exe "https://pedrofagundesoic.github.io/virtus-social/social/queue.json"` mostra os slugs novos e cada PNG abre pela URL pública.

Scripts prontos em `social/compose/tools/` (rodar de dentro do scratchpad): `audit.py` e `common.py` (site), `ui.sh`/`tapt.sh`/`goto.sh`/`dump.sh`/`ashot.sh` (Android; exportar `T=<pasta tools>`), `unsplash.py` (fotos), `sheet.py` (folha de revisão).

## Memória do projeto
- `social/compose/posts.json` = histórico completo de todos os posts (legenda, data, tela usada). A fila pública só tem os pendentes.
- `social/compose/photos/credits.json` + `screens.json` = de onde veio cada foto e como foi composta (dá para regerar).
- `social/compose/QUALIDADE.md` = falhas já publicadas e regras para não repetir.
- `APP-CORRECOES.md` = documento único de correções do app (em aberto / resolvido / descartado). Atualizar a cada verificação.

## Windows
- `curl.exe`, nunca `curl`. URLs entre aspas duplas.
- `py -3.12`, não `python`.
- Segredos: `%USERPROFILE%\.social.env` (fora do repo) + Secrets do GitHub. Este repositório é PÚBLICO: nada de token, senha ou e-mail em arquivo commitado.
