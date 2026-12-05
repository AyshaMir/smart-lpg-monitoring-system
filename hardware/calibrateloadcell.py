"""Calibrate the load cell using an object of known weight.

Keep the empty platform on the load cell during tare measurement.
Calculates TARE_RAW and COUNTS_PER_KG for sensors.py.
Run on the Pico with firmware/hx711.py installed.
"""

from time import sleep
from hx711 import HX711

DT_PIN = 18
SCK_PIN = 19
KNOWN_WEIGHT_KG = 5

hx = HX711(DT_PIN, SCK_PIN)


def countdown(msg, seconds):
    print(msg)
    for s in range(seconds, 0, -1):
        print("  %d..." % s)
        sleep(1)


countdown("1) Empty platform only. Measuring tare in", 5)
tare = hx.read_avg(30)
print("Tare:", tare)

countdown(
    "2) Place the %.3f kg weight. Measuring in" % KNOWN_WEIGHT_KG,
    10
)

loaded = hx.read_avg(30)
print("Loaded:", loaded)

if tare is None or loaded is None or loaded == tare:
    raise SystemExit(
        "Calibration failed - run testloadcell.py again."
    )

counts_per_kg = (loaded - tare) / KNOWN_WEIGHT_KG

countdown("3) Remove the weight. Checking zero in", 5)

zero_check = hx.read_avg(30)

if zero_check is None:
    raise SystemExit("No reading - check wiring.")

print(
    "Weight after removing: %.3f kg (should be ~0)"
    % ((zero_check - tare) / counts_per_kg)
)

print("\nPaste these into firmware/sensors.py:")
print("TARE_RAW = %d" % round(tare))
print("COUNTS_PER_KG = %.1f" % counts_per_kg)
print("EMPTY_CYLINDER_KG = 0.0 if the container was included in the tare.")

print("\nLive weight (Ctrl+C to stop):")

while True:
    r = hx.read_raw()

    if r is not None:
        print("%.3f kg" % ((r - tare) / counts_per_kg))

    sleep(0.5)