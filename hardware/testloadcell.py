"""Live readout: raw value and change from the first reading. Ctrl+C to stop.

Start it with nothing touching the cell, then press / release and watch 'change'.
A working 10 kg cell moves by hundreds of thousands of counts with ~1 kg.
"""
from hx711 import HX711

DT_PIN = 18
SCK_PIN = 19

hx = HX711(DT_PIN, SCK_PIN)

base = None
while base is None:
    base = hx.read_raw()
print("start value:", base)

while True:
    r = hx.read_raw()  # waits for the chip, so ~10 prints/second
    if r is None:
        print("no response")
    else:
        print("raw %9d   change %9d" % (r, r - base))