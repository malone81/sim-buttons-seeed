import board
import time
from digitalio import DigitalInOut, Direction, Pull
from adafruit_hid.keyboard import Keyboard
from adafruit_hid.keycode import Keycode
import usb_hid

Btn1Pin = board.D0
Btn2Pin = board.D1
Btn3Pin = board.D2
Btn4Pin = board.D3
Btn5Pin = board.D4
Btn6Pin = board.D5

Btn2 = DigitalInOut(Btn2Pin) 
Btn2.direction = Direction.INPUT
Btn2.pull = Pull.UP
time.sleep(0.5)
Btn3 = DigitalInOut(Btn3Pin) 
Btn3.direction = Direction.INPUT
Btn3.pull = Pull.UP
time.sleep(0.5)
Btn4 = DigitalInOut(Btn4Pin) 
Btn4.direction = Direction.INPUT
Btn4.pull = Pull.UP

time.sleep(1)

kbd = Keyboard(usb_hid.devices)

# define output LED
led = DigitalInOut(board.LED_RED)
led.direction = Direction.OUTPUT

# flash the LED when booting
for x in range(0, 3):

	led.value = False
	time.sleep(0.2)
	led.value = True
	time.sleep(0.2)
	
time.sleep(1.0)

print("Initialised correctly")
while True:
	if not Btn2.value:
		kbd.press(Keycode.V)  # "Press"...
		while not Btn2.value:
					pass  # Wait for it to be ungrounded!
		time.sleep(0.05)
		kbd.release_all()  # ..."Release"!
	if not Btn3.value:
		kbd.press(Keycode.LEFT_CONTROL, Keycode.B)  # "Press"...
		while not Btn3.value:
					pass  # Wait for it to be ungrounded!
		time.sleep(0.05)
		kbd.release_all()  # ..."Release"!
	if not Btn4.value:
		kbd.press(Keycode.ESCAPE)  # "Press"...
		while not Btn4.value:
					pass  # Wait for it to be ungrounded!
		time.sleep(0.05)
		kbd.release_all()  # ..."Release"!
	time.sleep(0.05)
