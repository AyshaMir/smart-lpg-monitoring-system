"""Test LEDs and buzzer using production alert logic."""

from time import ticks_ms, ticks_diff, sleep_ms
from alerts import AlertController
from indicators import IndicatorController

alerts = AlertController()
indicators = IndicatorController()

cases = [
    ("Normal", 80, False, 3000),
    ("Low LPG", 15, False, 18000),
    ("Gas leak", 80, True, 5000),
    ("Low LPG and gas leak", 15, True, 5000),
    ("Leak cleared", 15, False, 5000),
    ("Normal restored", 80, False, 3000),
    ("Sensor fault", None, None, 3000),
]

try:
    for name, percent, leak, duration in cases:
        print("\nTesting:", name)

        start = ticks_ms()
        last_sample = None

        while ticks_diff(ticks_ms(), start) < duration:
            now = ticks_ms()

            fresh = (
                last_sample is None
                or ticks_diff(now, last_sample) >= 200
            )

            if fresh:
                last_sample = now

            result = alerts.update(
                percent,
                leak,
                now,
                fresh_sample=fresh
            )

            indicators.update(result)
            sleep_ms(20)

    print("\nHardware indicator test completed.")

finally:
    indicators.close()