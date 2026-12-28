import socket
# Create a TCP/IP socket
sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
# Connect to the server listening at localhost:1313
server_address = ('localhost', 1313)
try:
   sock.connect(server_address)
except ConnectionRefusedError:
        print("Sunucuya bağlanılamadı.")
        exit(1)
print("Sunucuya bağlanıldı.")
message = sock.recv(1024)
print('Sunucu: %s' % message.decode())
message = sock.recv(1024)
while True:
    try:
        num1 = int(input('Sunucu: %s' % message.decode()))
        break
    except ValueError:
        print('Please enter an integer.')
sock.sendall(str(num1).encode())
message = sock.recv(1024)
while True:
    try:
        num2 = int(input('Sunucu: %s' % message.decode()))
        break
    except ValueError:
        print('Please enter an integer.')
sock.sendall(str(num2).encode())
# Receive reply from server
reply = sock.recv(1024)
print('Sunucu: Sonuç: %s' % reply.decode())
# Close the server connection
sock.close()
print('Bağlantı kapatıldı.')