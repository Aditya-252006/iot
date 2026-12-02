import time
import sys
import urllib.request as url

path = '/home/pi/ETS_IoT KIT demo/DemoCode/BME280'
sys.path.append(path)
import BME280lib as bme

# Replace with your own ThingSpeak Write API Key.
WRITE_API_KEY = 'YOUR_WRITE_API_KEY'

while True:
    t, p, h = bme.readBME280All()
    print('temperature:', t)
    print('pressure:', p)
    print('humidity:', h)

    request_url = (
        'https://api.thingspeak.com/update?api_key={}&field1={}&field2={}&field3={}'
        .format(WRITE_API_KEY, t, p, h)
    )
    response = url.urlopen(request_url)
    response.close()
    time.sleep(15)  # ThingSpeak free channels generally require an update interval.
