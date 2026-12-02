import sys
import time

sys.path.append('/home/pi/Adafruit-Raspberry-Pi-Python-Code-legacy/Adafruit_MCP230xx')
from Adafruit_MCP230xx import Adafruit_MCP230XX

mcp = Adafruit_MCP230XX(busnum=1, address=0x20, num_gpios=16)

mcp.config(9, mcp.INPUT)
mcp.pullup(9, 1)
mcp.config(10, mcp.INPUT)
mcp.pullup(10, 1)

for pin in range(9):
    mcp.config(pin, mcp.OUTPUT)
    mcp.output(pin, 0)

while True:
    pin9 = mcp.input(9)
    pin10 = mcp.input(10)
    print("Pin 9 = %d" % pin9)
    print("Pin 10 = %d" % pin10)

    if pin9 == 0:
        mcp.output(0, 1)
        mcp.output(4, 0)
    elif pin10 == 0:
        mcp.output(0, 0)
        mcp.output(4, 1)
    else:
        mcp.output(0, 0)
        mcp.output(4, 0)
