import usb_hid
from adafruit_hid.keyboard import Keyboard
from keyboard_layout_win_fr import KeyboardLayout
from keycode_win_fr import Keycode

#shutdown troll 15 minutes

kdb = Keyboard(usb_hid.devices)
layout = KeyboardLayout(kdb)


time.sleep(2)

kdb.send(Keycode.WINDOWS, Keycode.MAJ, Keycode.ENTER)
time.sleep(2)
layout.write("shutdown -s -t 900\n")
kdb.send(Keycode.ENTER)

