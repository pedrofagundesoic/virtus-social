# Qualidade dos posts — falhas conhecidas e como evitar

Registro de problemas que passaram para posts publicados. Ler antes de montar um lote.

## 2026-10-10 · `2026-10-10-pagadores-do-mes` — mancha em volta do dedo

**O que aconteceu:** foto `voRfgeyiBKA` (polegar sobre a tela do iPhone). O `photo-screen.py` com `occlude: true`
devolveu à imagem os pixels da foto que "não pareciam tela" — além do polegar, a **sombra do polegar sobre a tela
branca original** (cinza, pouco saturada, brilho médio). Resultado: uma mancha cinza borrada em volta da ponta do
dedo, apagando parte do card "BBDC4". Ajustar `screen_sat`/`screen_v` só diminuiu a mancha. O dono aprovou mesmo
assim (prioridade: volume), mas pediu registro.

**Causa:** a máscara de oclusão é uma heurística de cor (HSV). Sombra de dedo, reflexo e pele clara ficam na
fronteira entre "tela" e "objeto na frente" — não há limiar que separe bem.

**Regras daqui em diante:**
1. **Preferir fotos sem nada na frente da tela** (dedos só nas bordas do aparelho). É o caso mais comum e não precisa de `occlude`.
2. Se usar `occlude`, revisar a área do dedo **com zoom 100%** (recorte da região, não a miniatura) antes de mostrar ao dono, e citar o ponto na aprovação.
3. Mancha visível = trocar a foto. Não tentar "consertar" com limiar.
4. Melhoria futura possível: máscara de oclusão desenhada à mão (polígono do dedo em `screens.json`) em vez de heurística de cor.

## 2026-10-14 · `2026-10-14-historico-por-ativo` — print menor que a tela, faixa preta e dedo fantasma

**O que aconteceu:** foto `p0Sn8X2htRs` (dois polegares, iPhone inclinado). Três defeitos ao mesmo tempo:
1. **Quad pequeno demais**: sobrou a tela branca original na lateral esquerda e na base (cantos medidos no olho, em grade de 100 px).
2. **Faixa preta no topo**: `status_bar: 70` pintou uma barra preta que não existe no aparelho real; ficou parecendo defeito.
3. **Dedo fantasma**: `occlude` + `occlude_box` cortou a ponta do polegar pela metade e deixou resto do botão azul da tela antiga.
O dono aprovou pelo volume, mas pediu registro.

**Regras daqui em diante:**
5. Medir cada canto do quad em grade fina (≤ 25 px) com zoom no canto — nunca na grade do corpo inteiro.
6. `status_bar` só quando o print não tem barra e a área existe no aparelho; na dúvida, 0.
7. Sem dedo sobre a tela (reforça a regra 1). Dedos só na borda do aparelho.
8. `photo-screen.py` agora mede o **anel de 6–16 px fora do quad**: se tiver muitos pixels claros e pouco saturados (tela original aparecendo), avisa `SOBRA DE TELA` por lado. Corrigir até não haver aviso.
9. Revisar cada foto composta com `py -3.12 qa-photo.py <out-id>` (cantos ampliados 1:1) antes de renderizar o post.

**Achado retroativo (19/10):** a checagem nova também acusou `life-patrimonio-iphone` (post de 30/09): fresta da
barra roxa da tela original na base do aparelho. Já publicado; fica como evidência de que a revisão no olho não basta.

## 2026-11-04 · Aprendizados deste lote (não chegou a publicar)

- **Tela verde é o melhor caminho:** `--detect-green` + `chroma: true`. Dedos e notch ficam exatos.
- **Reflexo verde na pele:** o despill só pode tocar pixel com `g > r` e tom quente. A primeira versão (`g > r*0.86`) pintou de rosa os fundos neutros num retângulo em volta da tela. Conferir o fundo, não só o aparelho.
- **Não mostrar "Recomendada" nos prints:** o nome está em troca (`APP-CORRECOES.md`, item 1.1). No site, capturar com largura ≤ 1000 px, que esconde a barra lateral, ou no celular.
- **Conferir o print antes:** "Todos" quebrado no Android e "BVAR11 >999%" apareciam em telas candidatas. Se o defeito é do app, trocar a tela ou a plataforma.

## 2026-11-09 · Aprendizado deste lote (não chegou a publicar)

- **`--detect-green` erra quando a mão corta um lado da tela:** o reflexo verde na pele entra na região e o quad abre para fora. O aviso de SOBRA DE TELA não pega isso. Olhar sempre a folha do `qa-photo.py`; se um lado do contorno vermelho sair do aparelho, corrigir o canto à mão.


## 2026-11-16 · Aprendizados deste lote (não chegou a publicar)

- **Notebook prateado:** o aviso de SOBRA DE TELA dispara por causa da moldura clara, mesmo com a tela coberta. Nesse caso, quem decide é a folha do `qa-photo.py`: se não houver verde nem tela antiga do lado de fora do contorno, o aviso é falso.
- **Friso verde de 1 px na borda:** o quad do `--detect-green` fica um pouco para dentro. Ampliar 7–10 px a partir do centro. Com `chroma: true`, o print só entra onde a foto é verde, então ampliar não invade a moldura.
- **Raio dos cantos com tela verde:** usar raio pequeno (0,03) e deixar o verde da foto recortar os cantos. Com raio maior que o da tela, sobram cantos verdes.
- **Print do site no computador vira texto miúdo no post:** para mostrar números, usar o site no celular (variant `phone`) e recortar só o card.
- **Dados reais de empresa (balanço):** usar letra miúda própria (`fine`) em vez de "Dados de amostra", e citar na legenda só o que bate com a fonte oficial.

## 2026-11-27 · `2026-11-27-watchlist-instagram` — publicado DUAS vezes no Instagram

**O que aconteceu:** às 22:00 o post saiu no IG (`DgRGA93DZks`). Ao salvar o `social/state.json`, o GitHub recusou o push
("fatal error in commit_refs_rules", erro interno dele) e a execução falhou. Às 23:00 a execução seguinte leu o state antigo,
achou o dia sem post e publicou de novo (`DgRJaMwDZOI`).

**Correção (28/11):**
- O publicador consulta o próprio Instagram e Facebook antes de postar (`postedTodayOnPlatforms`): se já há post de hoje a partir das 18:00, não posta e atualiza o state. Vale também para `--force`.
- O passo "persist state" tenta o push até 5 vezes, com espera crescente.

## 2026-11-30 · Aprendizados deste lote (não chegou a publicar)

- **Despill criava pontos rosados** em fundo cinza-esverdeado (parede, mármore, teclas). Isso afetou `life-subcarteiras` (publicado em 30/11, efeito sutil) e as fotos de 02/12 e 04/12, refeitas antes de publicar. Usar `"despill_mode": "clamp"` em toda foto nova.
- **Polegar sobre a tela** (regra 7): `1ogDX3ENG5U` foi descartada porque o polegar cobria o 4º item e a barra de navegação.
- **Tela pequena na foto** (notebook com tela de 600 px em 3000) deixa o print ilegível. Escolher fotos em que a tela ocupe pelo menos ~1/4 da largura, ou recortar mais fechado.
- **Recorte largo e baixo do Android** (card de 1080 × 600) fica minúsculo dentro do celular. Usar `variant: "card"` e recortar exatamente na borda do cartão do app, sem a margem escura nem a barra de rolagem.
- **Conferir se todo número citado aparece na imagem:** o Gordon do preço justo ficou cortado no fim do celular. A versão do site em 760 px mostra os três métodos juntos.

## 2026-12-14 · Aprendizados deste lote (não chegou a publicar)

- **Cartão do site com letra pequena:** capturar com a janela em ~540 px, não 760. O cartão ocupa a mesma área no post e o texto cresce cerca de 40%.
- **Não prometer mais do que o app ou a oferta entregam:** "sem letra miúda" e "o IR já está somado" foram trocados. Ler a página `/assinar` antes de falar de preço (ela avisa do IOF).
- **Contagem de anos:** o Safety score para em 15 anos. Conferir no Yahoo antes de citar "X anos seguidos".
