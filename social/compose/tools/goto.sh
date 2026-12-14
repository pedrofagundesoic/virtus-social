# goto.sh "<regex>": rola até aparecer
for i in 1 2 3 4 5 6 7 8 9 10 11 12; do sh "$T/ui.sh" | grep -q "$1" && exit 0; adb shell input swipe 540 1800 540 1000 700; sleep 1.2; done; echo "nao achei $1"; exit 1
