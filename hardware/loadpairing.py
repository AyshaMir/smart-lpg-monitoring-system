from machine import Pin
d = Pin(18, Pin.IN)
print([d.value() for _ in range(20)])