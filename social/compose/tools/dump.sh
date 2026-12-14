# dump.sh [n]: rola a tela n vezes e lista os textos sem repetir
: > dump.txt; for i in $(seq 1 ${1:-10}); do sh "$T/ui.sh" >> dump.txt; adb shell input swipe 540 1800 540 900 700; sleep 1.2; done; sed 's/ \[[0-9,]*\]\[[0-9,]*\]$//' dump.txt | awk '!s[$0]++' | grep -v '@'
