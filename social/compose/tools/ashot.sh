adb exec-out screencap -p > "a_$1.png" && py -3.12 -c "
from PIL import Image; im=Image.open('a_$1.png'); im.resize((im.width*2//5,im.height*2//5)).save('a_$1_s.png')"
