# textos e posições da tela do Android
export MSYS_NO_PATHCONV=1; adb shell uiautomator dump /sdcard/u.xml >/dev/null 2>&1; adb exec-out cat /sdcard/u.xml > u.xml; PYTHONIOENCODING=utf-8 py -3.12 -c "
import re,html
for m in re.finditer(r'(?:text|content-desc)=\"([^\"]+)\"[^>]*bounds=\"([^\"]*)\"',open('u.xml',encoding='utf-8').read()): print(html.unescape(m.group(1))[:300].replace(chr(10),' '), m.group(2))"
