#!/usr/bin/env bash
# Segura uma execução que chegou cedo até a janela de publicação, em vez de desistir.
# Motivo: em 01/12 e 15/12 o GitHub só rodou agendamentos à tarde e nenhum entre 18:00 e 23:59, e o dia ficou sem post.
# Só espera até MAX_WAIT (o GitHub encerra jobs com mais de 6 h). Nunca falha: na dúvida, segue e o publicador decide.
export TZ="${SOCIAL_TZ:-America/Sao_Paulo}"
HOUR="${SOCIAL_POST_HOUR:-18}"; MAX_WAIT=19800   # 5h30
now="${FAKE_NOW:-$(date +%s)}"                    # FAKE_NOW: só para teste
today=$(date -d "@$now" +%F); left=$(( $(date -d "$today $HOUR:00" +%s) - now ))
if [ "$left" -le 0 ]; then echo "$(date -d "@$now" +%H:%M): já passou das $HOUR:00, segue"; exit 0; fi
if [ "$left" -gt "$MAX_WAIT" ]; then echo "$(date -d "@$now" +%H:%M): cedo demais para esperar, segue"; exit 0; fi
if grep -q "\"lastRunDate\": \"$today\"" "${SOCIAL_STATE_FILE:-social/state.json}" 2>/dev/null; then echo "já há post de $today, não espera"; exit 0; fi
# execuções seguidas acordam com 1 min de diferença, para uma não atropelar a outra
left=$(( left + (${GITHUB_RUN_NUMBER:-0} % 12) * 60 + 20 ))
echo "$(date -d "@$now" +%H:%M): espera $((left / 60)) min, até $(date -d "@$((now + left))" +%H:%M)"
[ -n "$FAKE_NOW" ] || sleep "$left"
