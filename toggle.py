from machine import Pin
import time
switch_pins = [15, 14, 13, 12, 11]   # boutons
led_pins = [25, 10, 9, 8, 7]         # DELs correspondantes
switches = [Pin(pin, Pin.IN, Pin.PULL_DOWN) for pin in switch_pins]
leds = [Pin(pin, Pin.OUT) for pin in led_pins]
while True:
    for sw, led in zip(switches, leds):
        led.value(sw.value())
time.sleep(0.05)
