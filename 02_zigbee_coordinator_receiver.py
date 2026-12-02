import time
import serial

# Raspberry Pi example:
# s = serial.Serial(port='/dev/ttyUSB0', baudrate=9600,
#                   parity=serial.PARITY_NONE,
#                   stopbits=serial.STOPBITS_ONE,
#                   bytesize=serial.EIGHTBITS, timeout=1)

# Change COM4 to the coordinator's actual Windows serial port.
s = serial.Serial(port='COM4', baudrate=9600, timeout=1)

while True:
    msg = s.readline().strip()
    print("MSG", msg.decode())
    time.sleep(1)
