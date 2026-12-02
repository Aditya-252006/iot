import time
import serial

# Raspberry Pi example:
# ser = serial.Serial(port='/dev/ttyUSB0', baudrate=9600,
#                     parity=serial.PARITY_NONE,
#                     stopbits=serial.STOPBITS_ONE,
#                     bytesize=serial.EIGHTBITS, timeout=1)

# Change COM12 to the end device's actual Windows serial port.
ser = serial.Serial(port='COM12', baudrate=9600, timeout=1)

while True:
    msg = input('Enter text to send to coordinator')
    ser.write(msg.encode())
    time.sleep(1)
