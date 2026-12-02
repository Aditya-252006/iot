import time
import sys

sys.path.append('/home/pi/Adafruit-Raspberry-Pi-Python-Code-legacy/Adafruit_MCP230xx')
from Adafruit_MCP230xx import Adafruit_MCP230XX

mcp = Adafruit_MCP230XX(busnum=1, address=0x20, num_gpios=16)

for pin in range(9):
    mcp.config(pin, mcp.OUTPUT)
    mcp.output(pin, 0)

c = 0
while True:
    for pin in (0, 4, 8):
        mcp.output(pin, 1)
    time.sleep(1)

    for pin in (0, 4, 8):
        mcp.output(pin, 0)
    time.sleep(1)

    c += 1
    if c == 4:
        break
