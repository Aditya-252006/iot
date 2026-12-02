import bluetooth

# Replace with the Bluetooth MAC address of the server Raspberry Pi.
bd_addr = "B8:27:EB:D3:80:2E"
port = 1

sock = bluetooth.BluetoothSocket(bluetooth.RFCOMM)
sock.connect((bd_addr, port))

try:
    for i in range(5):
        message = input('Enter a message:')
        sock.send(message)
finally:
    sock.close()
