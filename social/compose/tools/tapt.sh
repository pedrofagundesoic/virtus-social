# tapt.sh "<texto exato>": toca no elemento
b=$(sh "$T/ui.sh" | grep -m1 "^$1 \[" | grep -oE '\[[0-9]+,[0-9]+\]\[[0-9]+,[0-9]+\]$'); [ -z "$b" ] && { echo "nao achei: $1"; exit 1; }
set -- $(echo $b | grep -oE '[0-9]+'); adb shell input tap $(( ($1+$3)/2 )) $(( ($2+$4)/2 ))
