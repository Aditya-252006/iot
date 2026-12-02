import time
import sys

path = '/home/pi/ETS_IoT KIT demo/DemoCode/BME280'
sys.path.append(path)
import BME280lib as bme

c = 0
while True:
    t, p, h = bme.readBME280All()
    print('temperature:', t)
    print('pressure:', p)
    print('humidity:', h)
    time.sleep(2)
    c += 1
    if c == 3:
        break
