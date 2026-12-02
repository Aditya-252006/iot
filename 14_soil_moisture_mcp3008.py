import time
import Adafruit_GPIO.SPI as SPI
import Adafruit_MCP3008

SPI_PORT = 0
SPI_DEVICE = 0

mcp = Adafruit_MCP3008.MCP3008(
    spi=SPI.SpiDev(SPI_PORT, SPI_DEVICE)
)

while True:
    adc_value = mcp.read_adc(0)
    moisture = 100 - (adc_value / 1023.0) * 100
    print('moisture content is', moisture)
    time.sleep(3)
