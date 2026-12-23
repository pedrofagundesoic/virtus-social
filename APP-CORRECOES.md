# Virtus: correções e novas funções (documento único)

Substitui `SUGESTOES-APP.md`, `-2`, `-3` e `-4` (rodadas de 24/09, 29/09, 07/10 e 13/10/2026; o texto completo de cada uma está no histórico do git).

**Última verificação:** 23/12/2026.
- **Web:** desktop 1440×900 e celular 390×844.
- **Android:** **v1.7.0** (Galaxy S25).
- **Conta de testes:** 15 ativos em 4 corretoras, compras de 2022–2023.
- **Fontes de conferência:** Yahoo Finance, Banco Central (séries 432, 433, 4389 e 13522), notícias do balanço 3T26 da Petrobras, resolvedores de DNS públicos e texto consolidado da Resolução CVM 20.

**Como usar:**
1. **Seção 1:** o que falta corrigir.
2. **Seção 2:** nova função proposta (movimentação de administradores).
3. **Seções 3 e 4:** histórico, para não reabrir o que já foi resolvido ou descartado.
4. **Seção 5:** guia de renda fixa para o desenvolvedor (cadastrar, editar, resgatar e precificar CDB, LCI, LCA, Tesouro e outros).

---

## 1. Em aberto

### 🟡 1.13 Lançamentos absurdos são aceitos sem aviso (novo, 30/11)

O CSV de lançamentos da conta de testes tem quatro registros de maio de 2026 que o app aceitou sem nenhum alerta:
- **Venda de BBDC3 a R$ 600,00** (36 ações = R$ 21.598,15). O fechamento do dia (19/05) foi R$ 15,13, ou seja, 40 vezes acima.
- **Compra de BBDC3 a R$ 21,98** no mesmo dia, 45% acima da cotação.
- **Venda de 3 ITUB4** sem nenhuma compra anterior.
- **"JCP" em HGLG11**, que é fundo imobiliário e não paga JCP.

**Efeito:** em Análises → Ano, os "Aportes" de 2026 aparecem como −R$ 20.965,82. O app trata a venda fictícia como retirada de dinheiro, sem ganho, e a rentabilidade fica coerente. Mesmo assim, o número confunde qualquer leitura do ano.

**Sugestão (retoma o item #5 de 24/09):**
- Avisar quando o preço digitado se afasta mais de 20% do fechamento do dia.
- Bloquear venda acima da quantidade em carteira, ou pedir confirmação.
- Restringir o tipo de provento à classe do ativo (FII: rendimento e amortização).

**Limpeza (30/11, a pedido do dono):** os quatro lançamentos foram apagados. A conta voltou a ter só as 15 compras originais. Em 2026 os aportes ficaram em R$ 0,00 e o resultado em +R$ 5.882,56 (+8,96%), exatamente o valor que sai das cotações reais (Yahoo) mais os proventos.

**Achado ao apagar:** os lançamentos de BBDC3 e ITUB4 não aparecem em nenhuma tela, nem no site nem no app, porque a posição desses ativos é zero ou negativa. O ativo some da Carteira e não há lista de posições encerradas. Para apagar, foi preciso fazer uma compra temporária de 1 ação (BBDC3) e de 4 ações (ITUB4), apagar os lançamentos e depois a compra temporária. **Sugestão:** uma seção "Posições encerradas" na Carteira, ou uma lista de todos os lançamentos em Conta, com editar e excluir.

### 🟡 1.15 Safety score: anos seguidos param em 15 (novo, 14/12)

TAEE11 mostra "15 anos seguidos pagando", no app e no site. O histórico do Yahoo tem proventos em todos os anos de 2008 a 2026, ou seja, 19. Em BBSE3 o número está certo (14 anos, de 2013 a 2026). Parece haver um teto de 15 na conta.

**Sugestão:** mostrar o número real, ou "15 anos ou mais".

### ⚪ 1.16 Pequenos pontos (novo, 14/12)

- **Selo antigo:** em Nova aplicação, o Android ainda diz "Importar nota de corretagem (Premium)". Agora há um plano só. **Sugestão:** tirar "(Premium)" e procurar outros selos no app e no site.
- **Payout diferente:** o Safety score de TAEE11 mostra ≈62% no Android e ≈63% no site. A conta (DY × P/L) dá 62,9%, então o certo é 63%: o Android parece truncar em vez de arredondar.
- **Próximos pagamentos no site:** o título diz "10 anunciados", mas a lista mostra 8 e não avisa que há mais. O Android resolve bem: "+ 4 pagamentos mais à frente".
- **Para conferir:** em Nova aplicação, o Android mostrou só "+ Outra" em "Onde está esse ativo?", embora a conta tenha ativos em 4 instituições. Vi uma vez só; pode ter sido o carregamento.

### 🔴 1.19 Tesouro Direto: quantidade arredondada e preço inventado (novo, 23/12)

**Teste:** Tesouro Selic 2029, R$ 5.000,00 em 02/01/2026, pelo formulário de renda fixa do site.

**O que o app gravou:** "0,28 × R$ 17.857,14". Ele arredondou a quantidade para 0,28 e calculou o preço que fecha R$ 5.000 (R$ 5.000 ÷ 0,28).

**O correto:** pelo preço oficial de 02/01/2026 (Tesouro Transparente, PU de compra R$ 18.067,30), R$ 5.000 compram 0,2767 título. Na prática, o Tesouro negocia de 0,01 em 0,01: são 0,27 título, custando R$ 4.878,17.

**Efeito:** a posição aparecia com R$ 5.749,74 e +15,0%. Corrigida à mão para 0,27 × R$ 18.067,30, mostra R$ 5.544,39 e +13,66%. Os dois valores conferem com o PU de venda de 22/12 (R$ 20.534,79).

**Sugestão:** buscar o PU do dia da aplicação e calcular `quantidade = valor ÷ PU`. Arredondar **para baixo** em 0,01 e mostrar "você comprou 0,27 título por R$ 4.878,17". Nunca alterar o preço para fechar o valor digitado.

### 🔴 1.20 LCI, LCA, CRI e CRA emitidas a partir de 2027 pagam 5% de IR (novo, 23/12)

A **Lei 15.588/2026** (sancionada em 15/12/2026, segundo a imprensa; não consegui abrir o texto no site do Planalto) cria IR de 5% sobre o rendimento de LCI, LCA, CRI, CRA e LIG **emitidas a partir de 01/01/2027**, retido na fonte e sem tabela regressiva. As emitidas até 31/12/2026 continuam isentas.

**No app hoje:** a LCI de teste (aplicação em 02/01/2026) aparece corretamente como isenta. Não há, porém, campo de **data de emissão**, só "data da aplicação". Toda LCI cadastrada a partir de janeiro vai aparecer como isenta, e isso estará errado.

**Sugestão:**
- Para LCI, LCA, CRI e CRA, perguntar a data de emissão. Na falta dela, assumir a data da aplicação.
- Aplicar 5% sobre o rendimento quando a emissão for de 2027 em diante.
- No detalhe, mostrar "IR de 5% (Lei 15.588/2026)" ou "Isenta (emitida até 2026)".
- Conferir o texto final no Diário Oficial antes de implementar: as fontes divergem entre "emitidas" e "emitidas e integralizadas" até 31/12/2026.

### 🟡 1.21 Renda fixa: o que falta (23/12)

- **Tesouro Reserva** não está na lista de títulos do app.
- **Resgate e vencimento:** não testei "Registrar resgate", que já aparece na tela.

### 🟡 1.17 Snowflake dá zero quando falta dado (novo, 21/12)

BBSE3 tira **0/6 em Saúde** com o texto "Sem dívida/PL e margem, não pontua". Ela é uma holding de seguros sem dívida relevante, e o zero por falta de dado derruba a nota total para 16/30, como se a empresa fosse frágil.

**Sugestão:** quando faltar dado, mostrar "sem dado" e calcular a nota sobre as dimensões disponíveis (o Ranking de Proventos já faz isso: "pesos renormalizados quando falta dado").

### ⚪ 1.18 Para conferir (21/12)

- **Posições encerradas:** o Playbook do Android diz que o que foi vendido fica em "Posições encerradas, no fim da Carteira". Isso resolve o achado de 30/11 (item 1.13), mas a conta de amostra não tem posição encerrada para testar.
- **Renda fixa:** ver a seção 5. Hoje a classe "Renda Fixa" usa o formulário de ações e não rende.

### 🟡 1.3 Titãs da Renda: pontos a completar (12/11; atualizado 16/11)

- **Nota × composição: resolvido.** A tela agora diz "Nota VRE e pilares calculados no rebalanceamento de 01/10/2026".
- **Textos antigos:** confirmar que os textos por empresa não ficaram acessíveis por API, cache ou versões antigas do app.
- **Divulgação:** manter sem citar o retorno do backtest em anúncios.

### ⚪ 1.5 Para o desenvolvedor conferir (inconclusivo)

- **Site em telas de 320 px:** o seletor "Ibovespa | CDI" sai da tela e a barra inferior fica parcialmente fora da área visível (visto em simulação em 04/11; não refiz).
- **"em 1 mês diferente":** hoje PETR4 mostra "em 2 meses diferentes", então não deu para ver se o singular foi corrigido.

### ⚪ 1.8 Da especificação da Movimentação da diretoria, ainda não testados

Assinante vê tudo, mas não testei com conta grátis (card borrado). Também não testei: notificação de mudança de selo, chip na Carteira e na Watchlist, PETR3 × PETR4 com o mesmo card, detector de rotina em ITUB4, textos nas lojas e o backtest da seção 2.7.

### ⚪ 1.9 Não verificados desde 24/09

Ficam para quando houver tempo de testar o cadastro de ponta a ponta.

Doc 1:
- **#3:** cotação "—" logo após o cadastro.
- **#4:** campo de data que rejeita barras.
- **#5:** limite para percentuais fora da realidade.
- **#13:** a data volta para "hoje" a cada lançamento.
- **#14:** a tela recarrega inteira depois de salvar.

Doc 2:
- **#10:** data cortada em "Pagamentos recentes" no celular.

## 2. Função Premium: **Movimentação da diretoria** (insiders)

**Situação em 04/11:** implementada no site e no Android 1.5.0, com card no ativo, Radar de insiders e item na página de planos. Os selos de PETR4 conferem com a tabela da 2.4 ("comprando · pouco relevante", R$ 254,3 mil × R$ 33,4 mil, 0,003 bp, controlador vendeu R$ 9 bi). Falta o que está em 1.8. A especificação fica aqui como referência.

> Pedido do dono, 28/10/2026. Usa o novo endpoint da BRAPI Pro `GET /api/v2/stocks/insider-transactions` (dados oficiais da CVM desde 2018). Tudo o que está aqui foi testado na API real com PETR4, VALE3, MGLU3 e ITUB4, os tickers liberados sem token: 5.747 registros.

### 2.1 O que o usuário vê

Para cada ação, um selo que responde em uma linha: **"Nos últimos 6 meses, quem administra a empresa está comprando, vendendo ou parado? E isso é relevante?"**

| Selo | Quando |
|---|---|
| 🟢 **Diretoria comprando** · *relevante* / *forte* | compras líquidas, de forma consistente, e de tamanho relevante (ver 2.4) |
| 🔴 **Diretoria vendendo** · *relevante* / *forte* | vendas líquidas, de forma consistente, e de tamanho relevante |
| ⚪ **Estável** | há negociação, mas sem direção clara ou de tamanho pequeno |
| — **Sem negociações** | nenhuma compra ou venda em bolsa no período |
| ⏳ **Dados desatualizados** | o último relatório na CVM tem mais de 3 meses |

O selo aparece junto do **Preço justo (Bazin · Graham · Gordon)**, do **Safety score** e do **Snowflake**, formando um **painel de sinais** do ativo: preço, segurança do dividendo e comportamento de quem está dentro da empresa.

### 2.2 Como a API funciona (fatos medidos, que mudam o desenho)

1. **Relatório mensal, por empresa e por grupo de cargo, sem identificar a pessoa.**
   - Os registros vêm agrupados em `roleGroup`: `controller`, `board`, `director`, `statutoryBody`, `fiscalCouncil`.
   - **Não dá para contar "quantos diretores compraram".** A "abrangência" do sinal tem que ser medida em **meses** e **grupos de cargo** com a mesma direção.
2. **PETR3 e PETR4 retornam os mesmos dados**, porque o relatório é por CNPJ. É preciso guardar por empresa (CNPJ) e exibir em todos os tickers dela.
3. **`direction` (credit/debit) não é compra/venda.** Inclui posse, saída do cargo, bonificação, empréstimo etc. O sinal precisa de **`movementType`**. Tipos observados nos 4 tickers, de 5.747 registros:

   | Tratamento | `movementType` (contagem observada) |
   |---|---|
   | **Compra em bolsa (entra no sinal)** | Compra à vista (1.293) · Compra (27) · Compra à termo (3) |
   | **Venda em bolsa (entra no sinal)** | Venda à vista (2.724) · Venda (29) · Venda à termo (8) |
   | **Fora do sinal, mostrar como contexto** | Ações de plano de remuneração (86) · Homologação de subscrição (8) |
   | **Ignorar** | Posse (322) · Desligamento/saída (317) · Desdobramento/bonificação (269) · Outras Entradas (435) / Outras Saídas (57) · Contratação/Devolução de empréstimo (129) · Grupamento (18) · Doação (20) · Herança (2) · Ações reduzidas (2) |

   "Posse" e "Desligamento/saída" são o **saldo de quem entrou ou saiu do cargo**. Se fossem contados, uma troca de diretoria viraria um falso "comprando" ou "vendendo".
4. **Atraso de divulgação.** Da data do negócio (`transactionDate`) até a data de divulgação (`filingDate`), a mediana foi de **30 dias**, o percentil 90 de **231 dias** e o máximo de 1.646 dias (refilings).
   - Para não "ver o futuro", **a janela deve ser por `filingDate`**: só conta o que já era público.
   - A tela deve mostrar "Último relatório: set/2026 · divulgado em 13/10/2026".
5. **Versões.** A API devolve a última versão de cada relatório. Com `allVersions=true` vêm versões antigas, que **não podem ser somadas** (repetem movimentações). Guardar `id` + `version` e usar só a versão mais recente.
6. **Saldos iniciais não vêm na lista**, então não é possível saber a posição total do insider, só o fluxo.
7. **Limites:**
   - até 20 tickers por chamada e 100 registros por página;
   - o ITUB4 sozinho tem 3.395 registros (34 páginas) desde 2018;
   - a API respondeu **HTTP 429** com ~0,3 s entre chamadas; com 4 s entre páginas e espera crescente em caso de 429, funcionou.
   - **A carga inicial precisa ser lenta e incremental.**
8. **Atualização semanal** na BRAPI → job semanal (por exemplo, terça de madrugada) e incremental (`startDate` = última `filingDate` conhecida − 60 dias, por causa dos refilings).
9. **`companyRelation`:** usar `company`, ou seja, ações da própria empresa. Negociações em controladora ou controlada ficam fora do sinal.
10. **`securityType`:** usar só `Ações`. Ficam fora debêntures, opções e outros.

### 2.3 Cálculo (por empresa, janela padrão de 6 meses por `filingDate`; opções de 3 e 12 meses)

Dois grupos calculados **separadamente**:
- **Administração** = `board` + `director` + `statutoryBody` + `fiscalCouncil`. **É ela que define o selo.**
- **Controladores** = `controller`. Aparecem como contexto, porque venda de controlador costuma ser operação estrutural (oferta, venda de participação) e não "opinião" sobre o preço.

Para cada grupo:
```
compras  = Σ volume (movimentos de compra)        vendas = Σ volume (movimentos de venda)
saldo    = compras − vendas                        bruto  = compras + vendas
% compra = compras / bruto
meses_compra / meses_venda = nº de meses distintos (transactionDate) com compra / venda
intensidade_bps = |saldo| / valor_de_mercado × 10.000
intensidade_liquidez = |saldo| / volume_financeiro_médio_diário_3m
preço_médio_compra / preço_médio_venda = Σvolume / Σquantidade
```
Conferir `volume ≈ quantidade × preço unitário`; descartar a linha se divergir mais de 1%.

### 2.4 Regras do selo (padrões iniciais, recalibrar com o backtest da 2.7)

```
se não há relatório nos últimos 3 meses        → "Dados desatualizados"
se bruto == 0                                  → "Sem negociações"
direção = "comprando" se % compra ≥ 70% e saldo > 0 e meses_compra ≥ 2
          "vendendo"  se % compra ≤ 30% e saldo < 0 e meses_venda  ≥ 2
          senão "estável"
relevância (só se comprando/vendendo):
          "forte"      se intensidade_bps ≥ 5   ou intensidade_liquidez ≥ 100%
          "relevante"  se intensidade_bps ≥ 0,5 ou intensidade_liquidez ≥ 20%
          senão         → mostrar a direção com "pouco relevante" (cinza)
```
- **Venda pesa menos que compra.** Vendas acontecem por motivos pessoais: imposto, diversificação, vencimento de plano de remuneração. Por isso o texto do selo de venda é mais neutro, e a direção "vendendo" exige 3 meses, em vez de 2, para virar "relevante".
- **Detector de rotina:** se o mesmo grupo vendeu (ou comprou) no mesmo mês do ano em pelo menos 2 dos 3 anos anteriores, marcar "**padrão recorrente**" e rebaixar um nível. Isso segue a linha de Cohen, Malloy e Pomorski (2012), que separam negociações "rotineiras" das "oportunistas", e só as oportunistas tinham poder informativo. O caso típico é a venda mensal de bancos ligada a remuneração em ações (ver ITUB4 abaixo).
- **Os limites devem virar percentis:** depois do backtest, por exemplo, "relevante" = top 25% e "forte" = top 5% de `intensidade_bps` entre as empresas com negociação no período, recalculados todo mês.

**Casos de teste com dados reais** (janela 28/04 → 28/10/2026 por `filingDate`; valor de mercado da BRAPI em 28/10):

| Ticker | Grupo | Compras | Vendas | Saldo | % compra | Meses c/v | Intensidade | Selo esperado |
|---|---|---|---|---|---|---|---|---|
| PETR4 | Administração | R$ 254.340 | R$ 33.444 | +R$ 220.896 | 88% | 2 / 2 | 0,003 bp | 🟢 Comprando · *pouco relevante* |
| PETR4 | Controladores | 0 | R$ 8,97 bi | −R$ 8,97 bi | 0% | 0 / 3 | 124 bp | contexto: "Controlador vendeu R$ 8,97 bi" |
| VALE3 | Administração | R$ 1.107.336 | R$ 20.380 | +R$ 1.086.956 | 98% | 4 / 1 | 0,04 bp | 🟢 Comprando · *pouco relevante* |
| ITUB4 | Administração | R$ 147.944 | R$ 80,8 mi | −R$ 80,7 mi | 0% | 1 / 6 | 1,7 bp | 🔴 Vendendo · relevante → **padrão recorrente** (rebaixa) |
| MGLU3 | Administração | 0 | 0 | 0 | — | 0 / 0 | — | — Sem negociações |
| MGLU3 | Controladores | 0 | R$ 30,9 mi | −R$ 30,9 mi | 0% | 0 / 2 | 76 bp | contexto: "Controladores venderam R$ 30,9 mi" |

Esses números saem da API como ela respondeu em 28/10/2026 e podem mudar com refilings. Servem para conferir a implementação.

### 2.5 Telas

**App (Android/iOS) e site, no detalhe do ativo → aba Fundamentos**, card "**Movimentação da diretoria**", logo abaixo de "Preço justo":
1. Selo grande (2.1) + frase gerada: "Nos últimos 6 meses, a administração comprou R$ 1,1 mi e vendeu R$ 20 mil em ações da empresa, em 4 meses diferentes."
2. **Gráfico de barras mensal (12 meses)**: compras para cima (verde), vendas para baixo (vermelho), com a linha do preço da ação por cima.
3. Números: compras, vendas, saldo, % do valor de mercado e preço médio pago pela administração × cotação atual ("a administração comprou a R$ X em média; hoje R$ Y").
4. Alternar **Administração | Controladores | Todos** e **3m | 6m | 12m**.
5. Lista das últimas negociações: mês, grupo de cargo, compra/venda, quantidade, preço e corretora. A pessoa não é identificada, como na fonte.
6. Linha de contexto, fora do selo: "Plano de remuneração: X ações recebidas" quando houver.
7. Rodapé: "Último relatório: set/2026 · divulgado à CVM em 13/10/2026 · Fonte: CVM via BRAPI."
8. (i) **Como calculamos**: os tipos que contam, a janela por data de divulgação, os limites de relevância, o detector de rotina e o resultado do backtest (2.7). É o mesmo padrão do "como calculamos" dos Prováveis Pagadores.

**Outros pontos do app:**
- **Carteira e Watchlist:** um chip pequeno no card do ativo **só quando o selo é relevante ou forte** ("🟢 Diretoria comprando"). Sem chip nos demais casos, para não poluir.
- **Notificação (Premium):** "A administração da BBSE3 passou a comprar de forma relevante" quando o selo de um ativo da carteira ou da Watchlist **muda** para relevante ou forte. No máximo uma por ativo por mês.
- **Nova tela "Radar de insiders"** (em Análises → Análises premium, e no menu Premium do site): ranking das empresas por `intensidade_bps` de compra líquida da administração nos últimos 6 meses. Filtros: setor, só minha carteira ou Watchlist, comprando ou vendendo, relevância. Botão para ver o card do ativo.
- **Usuário grátis:** o card aparece borrado com "Disponível no Premium", igual às outras funções Premium.

**Site e lojas (divulgação):**
- Na lista do plano Premium da página inicial, acrescentar: "**Movimentação da diretoria: veja se quem administra a empresa está comprando ou vendendo as próprias ações (dados da CVM)**".
- Acrescentar o mesmo item na descrição da App Store e da Google Play e na tela de assinatura do app.
- Ao lançar, aproveitar para garantir o item 1.1: as funções de preço justo também precisam estar no site.

### 2.6 Backend

- **Tabelas:**
  - `insider_transactions`: `id` (PK, o id da BRAPI), `cnpj`, `report_date`, `filing_date`, `version`, `transaction_date`, `company_relation`, `role_group`, `direction`, `movement_type`, `security_type`, `security_class`, `quantity`, `unit_price`, `volume`, `intermediary`, `fetched_at`.
  - `insider_signal`: `cnpj`, `as_of`, `janela`, `grupo`, métricas da 2.3, `direcao`, `relevancia`, `recorrente`, `ultimo_relatorio`, `ultima_divulgacao`.
- **Universo:**
  - primeiro, empresas presentes em alguma carteira ou Watchlist;
  - depois, o Ibovespa;
  - depois, o universo do Ranking.
  - Deduplicar por CNPJ, com uma chamada por empresa, mesmo com dois tickers.
- **Jobs:**
  - **Carga inicial:** 2018→hoje, lenta, com espera crescente quando vier 429, retomável.
  - **Semanal incremental:** últimos 60 dias de `filingDate`.
  - **Recalcular `insider_signal`** depois de cada carga.
- **API interna:** `GET /api/insiders/:ticker?janela=6m&grupo=adm` → selo, métricas, série mensal e últimas 20 negociações. Cache de 24 h.
- **Valor de mercado e liquidez:** usar o que o app já busca na BRAPI (`marketCap`) e o volume diário do histórico de preços.
- **Ponto no tempo:** todo cálculo aceita `as_of` e usa só registros com `filing_date ≤ as_of`. Isso é obrigatório para o backtest e para o histórico do selo.

### 2.7 Validação antes de divulgar como "sinal" (importante)

- **O que diz a literatura:** compras de insiders tendem a anteceder retornos acima do mercado, com efeito maior em empresas pequenas e em compras concentradas. Vendas têm pouco poder informativo. Referências: Seyhun (1986); Lakonishok e Lee (2001); Cohen, Malloy e Pomorski (2012).
- **O que deu nos nossos dados, num teste rápido** com os 4 tickers grandes liberados (retorno da ação 3 meses depois de um mês com compra líquida da administração, comparado com a média de todos os meses):

  | Ticker | Após compra líquida | Após venda líquida | Todos os meses | n (compra / venda) |
  |---|---|---|---|---|
  | PETR4 | +10,3% | +6,7% | +8,0% | 44 / 17 |
  | VALE3 | +5,9% | +2,0% | +5,5% | 51 / 15 |
  | MGLU3 | +14,4% | +6,4% | 0,0% | 6 / 12 |
  | ITUB4 | 0,0% | +3,0% | +3,5% | 4 / 73 |

  Em empresas grandes o efeito foi **pequeno e inconsistente**, e a amostra é pequena demais para concluir. Isso combina com a literatura: em empresas muito acompanhadas por analistas, o sinal é fraco.

**Recomendação:**
- Lançar a função como **informação de contexto**, não como sinal de compra.
- Antes de qualquer texto do tipo "historicamente, empresas com compras relevantes da diretoria…", rodar o backtest completo, com todas as empresas, de 2019 a 2026:
  - janela por `filingDate`, sem olhar o futuro;
  - retorno em excesso ao Ibovespa em 3, 6 e 12 meses;
  - quebras por tamanho (terços de valor de mercado), por relevância e por rotina × oportunista;
  - publicar o resultado em "Como calculamos", como já é feito com os 95% de acerto dos Prováveis Pagadores.
- **Não usar no app os números e exemplos do texto do Gemini** ("5% a 10% ao ano", "3,5% em 3 meses", GOAU4/2015, HBOR3/2016). Não há fonte verificável para eles. Se forem usados, precisam de referência conferida.

### 2.8 Textos e conformidade

- **Linguagem neutra e descritiva:** "a administração comprou mais do que vendeu", e não "momento de compra". Selos sem verbo de ação para o usuário.
- **Aviso fixo no card:** "Informação pública divulgada à CVM (Resolução CVM 44/2021, art. 11). Negociações de administradores podem ter motivos pessoais e não indicam, por si só, a direção do preço. Não é recomendação de investimento."
- **Não identificar pessoas**, mesmo que algum dia a fonte passe a permitir. Mostrar só o grupo de cargo.

### 2.9 Critérios de aceite

1. Os casos da tabela da 2.4 produzem os selos esperados.
2. PETR3 e PETR4 mostram o mesmo card.
3. "Posse", "Desligamento/saída", bonificação, empréstimo e plano de remuneração **não** alteram compras, vendas nem saldo.
4. Com `allVersions=true` na carga, o saldo não muda (só a última versão conta).
5. Com `as_of` = 01/06/2026, nenhum registro com `filingDate` posterior entra no cálculo.
6. Usuário grátis vê o card borrado; Premium vê tudo, no app e no site.
7. O card aparece no site e no app com números idênticos.
8. A carga semanal termina sem erro 429 não tratado e é retomável.

---

## 3. Resolvido (para não reabrir)

| Item | Resolvido em | Como ficou |
|---|---|---|
| Datas "26 de Nov., 2026" na lista de proventos | 14/12 | "14/12/2026" |
| Valor atual × total da Distribuição com R$ 41,30 de diferença | 14/12 | Iguais (R$ 61.810,65) |
| Gráfico da projeção sem os meses | 14/12 | Inicial do mês embaixo de cada barra |
| Calendário no plano grátis (ideia de 09/11) | 14/12 | Sem efeito: não há mais plano grátis |
| Moeda base em Dólar ou Euro sem conversão | 07/12 | Converte pela PTAX do dia (€ 10.348,11 = R$ 63.761,95 ÷ 6,1617), no formato brasileiro |
| Dólar no período "Mês" com base no 1º dia útil | 07/12 | Base no fechamento do mês anterior (PTAX 30/11 → +2,17%) |
| Setores em inglês ("Finance", "Utilities") | 07/12 | "Holdings" e nomes em português |
| Projeção 12 meses começando no mês já fechado | 07/12 | "Estimativa dez/26–nov/27" |
| Resultado do trimestre em holdings (BBSE3) | 30/11 | Receita "não se aplica", com nota explicativa; EBITDA e lucro definidos na tela |
| Variação do lucro de PETR4 3T26 | 30/11 | +21,5%, igual ao divulgado |
| Nota VRE diferente entre app e site | 30/11 | PSSA3 79, CPFE3 70, SAPR11 85 nos dois |
| "Por instituição" com bases diferentes | 30/11 | App e site pelo valor de mercado (XP 37,7%) |
| Assistente dizia não ter o custo de aquisição | 30/11 | Responde com preço médio e resultado (PETR4: R$ 5.060,00 → +65,34%) |
| Alerta de concentração sem referência | 30/11 | "acima da referência de 50% em uma só classe" |
| "Rendimento" em PETR4 | 30/11 | Rotulado "atualização monetária do provento" |
| Site e app fora do ar no Wi-Fi da Vero (DNS de `up.railway.app`) | 16/11 | Domínio no Cloudflare; `www` resolve em todas as redes testadas |
| "Melhores Pagadoras" | 16/11 | Renomeado para "Ranking de Proventos" |
| Titãs: nota de hoje × composição do rebalanceamento | 16/11 | "Nota VRE e pilares calculados no rebalanceamento de 01/10/2026" |
| Dica "Toque no gráfico" | 16/11 | Presente no site (celular) e no Titãs |
| Lançamento ia sempre para a carteira padrão | 07/10 | Campo "Carteira" no formulário |
| Gerenciar carteiras | 07/10 | Renomear, definir padrão e excluir em Conta |
| "Editar ordens" escondido | 07/10 | Seção Movimentações no detalhe do ativo |
| Busca e ordenação de posições | 07/10 | Web e Android |
| Legenda do Mapa de Dividendos | 07/10 | "Quanto mais vivo o verde…" |
| Metodologia do "95% de acerto" | 07/10 | Link "como calculamos": 3345 ÷ 3512 |
| Cabeçalho da Watchlist | 07/10 | Compacto |
| Exportar dados | 07/10 | 3 CSVs em Conta |
| Gráfico de 12 meses com degrau / "411% do CDI" | 13/10 | Curva contínua (bate com as cotações reais) |
| YoC da carteira 0,06% | 13/10 | ≈ 9,8% |
| Virtus IR com dividendos zerados | 13/10 → 19/10 | Iguais ao CSV |
| "Recebido últimos 12M" R$ 36,95 / proventos do mês R$ 0,00 | 13/10 | Corretos |
| Fluxo de renda cortado no celular / rótulos sobrepostos | 13/10 | Lista no celular, sem sobreposição |
| Calendário do Android cortando valores | 13/10 | Valores completos |
| Três totais de 12 meses diferentes | 19/10 | Janela de 365 dias em todo lugar; o calendário diz a janela |
| Projeção 12M abaixo do histórico | 19/10 | Fórmula explicada na tela |
| CSV de posições sem proventos / com abreviações | 19/10 | Preenchido; nomes completos |
| Ponto decimal e data ISO no Android | 19/10 | Vírgula e dd/mm/aaaa |
| Patrimônio vazando do card (web, celular) | 19/10 | Cabe |
| E-mail no rodapé da barra lateral (web) | 19/10 | Só "Plano Premium" |
| Rótulo do IPCA no período "Mês" | 19/10 | "IPCA set/26" |
| "Prováveis Pagadores" com 80 mil px no celular | 13/10 | Filtro "Só minha carteira" |
| Proventos em dobro (mesmo provento duas vezes / registro provisório mantido) | 28/10 | Pares removidos; parcelas de PETR4 e KLBN11 preservadas (ver 1.2 sobre a queda maior que a esperada) |
| Botão "+" cobrindo a busca (Android) | 28/10 | Não cobre mais |
| BTLG11 sem corretora / "NUINV" nos filtros (Android) | 28/10 | "Fundos Imobiliários · NuInvest"; filtros "BTG Pactual", "Inter"… |
| Ponto decimal em P/L e P/VP (web) | 28/10 | "9,11" e "7,69" |
| Duas médias no mesmo gráfico (web) | 28/10 | "média R$ 486,82/mês" na linha e na legenda |
| Preço justo, Snowflake, Safety score e pares só no Android | 04/11 | Agora também no detalhe do ativo no site |
| Queda de proventos maior que as duplicatas | 04/11 | Conferido com a Yahoo: ITSA4 R$ 2.161,91 × R$ 2.159,30. TAEE11 difere R$ 90,03, exatamente os dois pagamentos de 26/11 ainda não recebidos |
| BVAR11 com "DY 5a >999%" no Ranking | 04/11 | Saiu da lista |
| Safety score "Payout 13" × "payout ≈ 100%" | 04/11 | "Payout ≈96% · nota 18", com legenda explicando as barras |
| Comparação com pares com DY inteiro | 04/11 | DY com decimais (ex.: 29,54 · 23,88) |
| LPA do Graham diferente do P/L | 04/11 | Mesmo LPA nos dois (R$ 4,73), com a data do balanço na tela |
| "Inspirado em Simply Wall St." no Snowflake | 04/11 | Removido |
| "Carteira Recomendada" trocado por "Titãs da Renda" | 09/11 | Site e app; endereço antigo redireciona; "peso sugerido", "Tese" e "Encaixe" renomeados |
| P/VP diferente do VPA do Graham | 09/11 | 5,54 = cotação ÷ VPA R$ 6,94 |
| Botão "Todos" quebrado (Android) | 09/11 | Em uma linha |
| "Adicionar" cobrindo o gráfico (Android) | 09/11 | Foi para o topo da tela |
| Radar: "bp" e nome longo da Klabin | 09/11 | "2,13% do valor de mercado"; "Klabin SA" |
| Titãs da Renda como carteira teórica por regra | 12/11 | Site e app 1.5.3: textos por empresa removidos; regras, pesos e universo publicados; backtest desde 04/2016 com operações; texto do topo e FAQ. Conferido: Ibovespa +240,65% (Yahoo +240,64%) e CDI +164,68% (BCB +164,82%) |
| "Passe o mouse" no site pelo celular | 12/11 | "Toque no gráfico para ver cada dia" |
| Top 5 com ticker repetido (Android) | 12/11 | Mostra o nome do fundo ou da empresa |
| Dietz muito diferente do TWR (Android) | 12/11 | TWR 11,22% e Dietz 11,72% na mesma janela |

## 4. Conferido e descartado (não era erro)

| Suspeita | Por que não era erro |
|---|---|
| Período "Mês" com IBOV +9,99% e carteira +7% (07/10) | Ibovespa real +9,66% na semana; carteira recalculada com cotações reais: +6,96% |
| IPCA +0,82% no mês (13/10) | É o IPCA de set/2026 divulgado pelo IBGE (0,82%, série 433 do BCB) |
| Gráfico do mês com salto no início (13/10) | O Ibovespa subiu 7,7% num único dia (05/10) |
| "Contexto macro": IPCA 12m 4,58%, CDI 13,65% (19/10) | Conferem com as séries 13522 e 4389 do BCB |
| PETR4 e KLBN11 com o mesmo provento pago 2–3 vezes (19/10) | São parcelas de um mesmo evento |
| Preço justo Bazin R$ 76,50 e Gordon R$ 67,54 (BBSE3, 28/10) | Batem com dividendos de 12 meses de ≈ R$ 4,59 por ação: 4,59 ÷ 6% e 4,59 × 1,03 ÷ (10% − 3%) |
| "Sem negociações" em BBSE3 com vendas na lista (04/11) | As vendas são de mar/2026 ou antes, fora da janela de 6 meses por data de divulgação |
| Proventos R$ 0,00 no período "Mês" (Android, 09/11) | Em novembro ainda não houve pagamento nessa carteira; os primeiros são em 12 e 16/11 |

## 5. Guia de renda fixa (para o desenvolvedor)

Escrito em 21/12/2026 a pedido do dono. Ensina o que o Virtus precisa para registrar, editar, resgatar e precificar ("cotizar") títulos de renda fixa: CDB, LCI, LCA, LC, CRI, CRA, debêntures e Tesouro Direto. Fundos de renda fixa ficam de fora: eles têm cota diária e come-cotas, e são outro projeto.

### 5.0 Atualização de 23/12 (Android 1.7.0)

O app já implementou boa parte deste guia: formulário próprio de renda fixa, oito tipos de título, seis indexadores, emissor com aviso do FGC, liquidez, juros periódicos, bruto, IR estimado e líquido, rentabilidade em % do CDI e distribuição por instituição e por emissor.
- **Teste com CDB de 97% e LCI de 85% do CDI** (R$ 10.000 cada, de 02/01/2026 a 23/12/2026): valores idênticos ao cálculo com a série oficial do CDI.
  - CDB: bruto de R$ 11.325,69 e líquido de R$ 11.060,56, com IR de 20%.
  - LCI: R$ 11.152,65.
- **Problemas:** o Tesouro (item 1.19) e a regra de 5% para LCI e LCA de 2027 (item 1.20).

### 5.1 O que o app faz hoje (verificado em 21/12)

- **Classe "Renda Fixa" (site):** o formulário é o mesmo de ações: ticker, quantidade, cotação, data e taxas. Não há emissor, indexador, taxa contratada, vencimento nem liquidez. Na prática, um CDB entra como uma "ação" de preço fixo e nunca rende.
- **Classe "Tesouro Direto" (site):** já tem a lista de títulos (Selic, Prefixado, Prefixado com Juros Semestrais e outros) e aceita quantidade fracionária, por exemplo 0,25. Não testei se o valor do título é atualizado todo dia pelo preço oficial.
- **Não testado:** o cadastro de renda fixa no Android.

### 5.2 Conceitos que o app precisa entender

| Campo | O que é | Exemplo |
|---|---|---|
| Emissor | Quem deve o dinheiro. Para o FGC, o que conta é o conglomerado | Banco Inter |
| Tipo | CDB, LC, LCI, LCA, CRI, CRA, debênture, Tesouro | CDB |
| Indexador | Como o título rende | Pós (CDI ou Selic), Pré, IPCA+ |
| Taxa | Percentual ou taxa contratada | 110% do CDI; 13% a.a.; IPCA + 6% a.a.; CDI + 1% a.a. |
| Data da aplicação | Início da contagem | 02/01/2026 |
| Vencimento | Quando o dinheiro volta | 02/01/2029 |
| Liquidez | Diária, no vencimento ou após carência | Diária |
| Carência | Data mínima para resgatar, se houver | — |
| Juros periódicos | Se paga juros (cupom) antes do vencimento | Semestral |
| Tributação | Tributado (IR regressivo) ou isento para pessoa física | LCI/LCA: isento |

**Dias úteis:** quase toda a renda fixa conta o tempo em dias úteis, na base 252. É preciso o calendário de feriados nacionais da ANBIMA. Um atalho confiável é usar as datas da série diária do CDI no BCB (SGS 12): ela só tem dias úteis.

### 5.3 Como calcular o valor de cada dia ("cotizar")

Há duas formas de dar preço a um título:
- **Na curva:** quanto vale se ficar até o vencimento, pela taxa contratada. É o padrão para CDB, LCI, LCA e LC, que não têm preço público.
- **A mercado:** quanto alguém pagaria hoje. É o padrão do Tesouro Direto, que tem preço oficial diário.

**Pós-fixado em % do CDI** (o caso mais comum):
- Fator do dia: `1 + CDI_dia × percentual`. O CDI do dia é o valor da série SGS 12, em % ao dia, dividido por 100.
- Valor: `V0 × produto dos fatores de cada dia útil`, da data da aplicação (inclusive) até a véspera da data de hoje.
- **CDI + spread:** fator do dia `(1 + CDI_dia) × (1 + spread)^(1/252)`.
- **Selic:** a mesma conta com a série SGS 11.

**Prefixado:**
- `V = V0 × (1 + taxa)^(DU/252)`, com DU = dias úteis desde a aplicação.

**IPCA + taxa:**
- `V = V0 × (IPCA acumulado no período) × (1 + taxa)^(DU/252)`.
- O IPCA é mensal (SGS 433). Entre uma divulgação e outra, o mercado usa o pro rata por dias úteis e a projeção da ANBIMA para o mês corrente.
- Cada emissor documenta sua defasagem (IPCA do mês anterior ou de dois meses antes). Na primeira versão, basta aplicar o IPCA mensal e o pro rata por dias úteis e avisar "valor estimado".

**Tesouro Direto (a mercado):**
- Usar o preço unitário (PU) oficial de cada dia, do Tesouro Transparente. O CSV público "PrecoTaxaTesouroDireto.csv" traz, para cada título, vencimento e dia, a taxa, o PU de compra e o PU de venda.
- Valor da posição: `quantidade × PU de venda (resgate) do dia`.
- Exemplo do arquivo: Tesouro Selic 2029, em 18/12/2026, PU de venda R$ 20.514,34.

**Caso de teste com dados reais (BCB, SGS 12):**
- **Aplicação:** R$ 10.000,00 em CDB de 100% do CDI, em 02/01/2026, com resgate em 18/12/2026.
  - 240 dias úteis com rendimento (02/01 a 17/12).
  - Fator 1,13520670; valor bruto **R$ 11.352,07**; rendimento R$ 1.352,07.
  - 350 dias corridos: alíquota de 20%, IR de R$ 270,41, valor líquido **R$ 11.081,65**.
- **Mesmo período, 110% do CDI:** bruto R$ 11.496,90.
- **Mesmo período, prefixado de 13% a.a.:** bruto R$ 11.234,43.
- Se o app chegar nesses valores, a conta está certa (diferenças de centavos vêm de arredondamento diário).

### 5.4 Impostos e custos

- **IR regressivo** (Lei 11.033/2004), sobre o rendimento, conforme os dias corridos desde a aplicação: até 180 dias, 22,5%; de 181 a 360, 20%; de 361 a 720, 17,5%; acima de 720, 15%. O banco ou a corretora retém na fonte no resgate, no vencimento ou no pagamento de juros.
  - Vale para CDB, LC, Tesouro e debênture comum.
  - Em dezembro de 2026, as fontes consultadas confirmam que a tabela segue em vigor: a alíquota única proposta pela MP 1.303/2025 não virou lei.
- **Isentos de IR para pessoa física:** debêntures incentivadas. LCI, LCA, CRI e CRA só se **emitidas até 31/12/2026**. As emitidas a partir de 2027 pagam 5% de IR sobre o rendimento, retido na fonte e sem tabela regressiva (Lei 15.588/2026; ver item 1.20). O app precisa da data de emissão desses títulos.
- **IOF regressivo** (Decreto 6.306/2007): só nos resgates feitos nos primeiros 30 dias. Começa em 96% do rendimento no 1º dia e zera no 30º, em uma tabela dia a dia que o app deve embutir.
  - Incide antes do IR: o IR é calculado sobre o rendimento já sem o IOF.
  - LCI e LCA não pagam IOF, porque já têm prazo mínimo maior que 30 dias.
- **Tesouro Direto:**
  - Taxa de custódia da B3 de 0,20% ao ano sobre o saldo, cobrada no resgate, no vencimento ou no pagamento de juros.
  - O Tesouro Selic é isento até R$ 10 mil por CPF.
  - Confirmar na tabela de tarifas da B3 antes de implementar; vi essa regra só em sites de terceiros.
- **Taxa de corretora:** em geral zero na renda fixa bancária. Manter o campo "taxas" para quem tiver.

O app deve mostrar sempre **bruto e líquido** e deixar claro que o líquido é estimado. O imposto de verdade é o que o banco retém.

### 5.5 Regras que mudam o cadastro

- **Prazo mínimo de LCI e LCA** (Resolução CMN 5.215, de 22/05/2025, que alterou a 5.119/2024; textos lidos no site do Banco Central):
  - LCI: 36 meses se atualizada mensalmente por índice de preços; 6 meses nos demais casos.
  - LCA: 12 meses se atualizada por índice de preços; 6 meses nos demais casos.
  - O emissor não pode recomprar nem resgatar antes desse prazo.
  - Consequência no app: avisar quando o vencimento digitado for menor que o prazo mínimo, e mostrar "resgate a partir de dd/mm/aaaa".
- **FGC:** CDB, LC, LCI e LCA são garantidos até R$ 250 mil por CPF, por conglomerado, com teto de R$ 1 milhão a cada 4 anos. Tesouro, CRI, CRA e debêntures não têm FGC.
  - Sugestão: um alerta "acima do limite do FGC neste emissor", no estilo dos alertas de concentração que o app já tem.
  - Confirmar os valores no site do FGC antes de publicar o alerta.

### 5.6 O que o usuário precisa conseguir fazer

**Cadastrar (nova aplicação):**
1. Escolher o tipo: CDB, LCI, LCA, LC, CRI, CRA, debênture ou Tesouro.
2. Para títulos bancários e de crédito, preencher emissor, indexador, taxa, valor aplicado, data da aplicação, vencimento e liquidez. Os campos mudam conforme o indexador: "% do CDI" ou "CDI + %" para pós; "% a.a." para pré; "IPCA + % a.a." para inflação.
3. Para Tesouro, escolher o título na lista e informar o valor ou a quantidade e a data. O app pode buscar o PU daquela data no CSV oficial e calcular sozinho o que falta.
4. Cada aplicação é um registro próprio, mesmo que seja do mesmo papel, porque o prazo do IR conta por aplicação.

**Editar:** corrigir taxa, datas, valor ou emissor e recalcular todo o histórico daquela aplicação. Avisar se a mudança afeta um resgate já registrado.

**Resgatar:**
- **Total:** encerra a aplicação. O valor sugerido é o líquido do dia, mas o usuário pode digitar o que caiu de fato, já que bancos arredondam.
- **Parcial:** reduz o principal proporcionalmente.
  - Para o Tesouro, usar a ordem de compra (a primeira compra sai primeira) para calcular o IR de cada parte.
  - Para CDBs com várias aplicações, deixar o usuário escolher de qual aplicação sai, com a mais antiga como padrão.
- **No vencimento:** o app encerra sozinho na data, com o valor da curva, e marca "aguardando confirmação" até o usuário conferir.

**Juros periódicos (cupons):**
- Títulos como Tesouro IPCA+ com Juros Semestrais, Tesouro Prefixado com Juros Semestrais e CDBs com juros mensais pagam renda antes do vencimento.
- **No Virtus, isso é provento:** deve aparecer na agenda e no "Proventos recebidos", com IR retido. O Tesouro Renda+ e o Educa+, a partir da data de conversão, pagam parcelas mensais, que também entram como renda.
- É o encaixe natural com o resto do app, que é sobre renda passiva.

**Mostrar na carteira:**
- Por aplicação: valor aplicado, valor bruto hoje, IR e IOF estimados, valor líquido, rentabilidade (em % e em % do CDI), vencimento, dias para o vencimento, liquidez e FGC.
- Na distribuição: a classe Renda Fixa, com a quebra por indexador (Pós, Pré, IPCA+) e por emissor.

### 5.7 Fontes de dados (todas públicas e gratuitas)

| Dado | Fonte |
|---|---|
| CDI diário | BCB SGS 12 (api.bcb.gov.br) |
| Selic diária | BCB SGS 11 |
| IPCA mensal | BCB SGS 433 |
| Preço e taxa do Tesouro | Tesouro Transparente, "PrecoTaxaTesouroDireto.csv" (atualização diária; testado em 21/12) |
| Feriados (dias úteis) | ANBIMA, ou as próprias datas da série SGS 12 |
| Projeção do IPCA do mês | ANBIMA (para o pro rata) |

### 5.8 Critérios de aceite

1. O CDB do caso de teste da seção 5.3 chega a R$ 11.352,07 brutos e R$ 11.081,65 líquidos.
2. Um Tesouro Selic 2029 cadastrado mostra, em 18/12/2026, `quantidade × R$ 20.514,34`.
3. Uma LCI pós-fixada com vencimento em menos de 6 meses gera aviso.
4. Um resgate no 10º dia de um CDB mostra IOF de 66% do rendimento e IR sobre o restante.
5. O cupom semestral de um Tesouro IPCA+ com Juros Semestrais aparece em Proventos na data de pagamento.
6. O CSV de posições exporta a renda fixa com emissor, indexador, taxa, vencimento, bruto e líquido.
