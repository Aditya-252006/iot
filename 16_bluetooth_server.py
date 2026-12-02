import bluetooth

server_sock = bluetooth.BluetoothSocket(bluetooth.RFCOMM)
port = 1
server_sock.bind(("", port))
server_sock.listen(5)

print("waiting for the clients")
client_sock, address = server_sock.accept()
print("accepted connection from", address)

try:
    for i in range(5):
        data = client_sock.recv(1024)
        if not data:
            break
        print("received[%s]" % data)
finally:
    client_sock.close()
    server_sock.close()
