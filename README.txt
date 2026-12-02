IoT Internal - 19 Programs
===========================

This folder contains 19 separate source files based on the uploaded IoT Internal PDF.

IMPORTANT
- These programs are written for the Raspberry Pi / ETS-IoT kit described in the PDF.
- They are not all runnable on a normal Windows PC.
- Install and configure the matching hardware libraries on the Raspberry Pi.
- The MCP23017 legacy library and BME280lib path must match your kit installation.
- For ZigBee, change COM4 / COM12 to the actual serial ports on your computer.
- For ThingSpeak, add your own Write API Key in file 10.
- For Bluetooth, change the MAC address in file 17 to your server Pi's address.
- Files 4-8, 12, 16 and 17 have Python 3-compatible print/input syntax; the original PDF
  used Python 2 syntax in several of these examples. Hardware libraries may still be legacy.
- File 15 is a Bash script, not Python.

Suggested run order for paired experiments:
- ZigBee: 02 coordinator first, then 03 sender.
- Bluetooth: pair using 15, run 16 server, then 17 client.
- MQTT: run 19 subscriber first, then 18 publisher.

Files:
01 OLED Hello World
02 ZigBee Coordinator Receiver
03 ZigBee End Device Sender
04 MCP23017 LED Blink
05 Push Button Controls LED
06 Two Buttons Control Two LEDs
07 LED and Buzzer Together
08 Push Button Controls Buzzer
09 BME280 Readings
10 BME280 ThingSpeak Upload
11 HC-SR04 Ultrasonic Distance
12 PIR Person Detection
13 Servo Motor
14 Soil Moisture via MCP3008
15 Bluetooth Pairing
16 Bluetooth Server
17 Bluetooth Client
18 MQTT Publisher
19 MQTT Subscriber
