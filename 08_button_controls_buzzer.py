import sys
import time

sys.path.append('/home/pi/Adafruit-Raspberry-Pi-Python-Code-legacy/Adafruit_MCP230xx')
from Adafruit_MCP230xx import Adafruit_MCP230XX

mcp = Adafruit_MCP230XX(busnum=1, address=0x20, num_gpios=16)
mcp.config(10, mcp.INPUT)
mcp.pullup(10, 1)
mcp.config(11, mcp.OUTPUT)

while True:
    pin10 = mcp.input(10)
    print("Pin 10 = %d" % pin10)
    if pin10 == 0:
        mcp.output(11, 1)
    else:
        mcp.output(11, 0)
