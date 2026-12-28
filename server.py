import socket
# Create a TCP/IP socket
sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
# Bind the socket to the port localhost:1313
server_address = ('localhost', 1313)
sock.bind(server_address)
# Listen for incoming client connections
sock.listen(1)
print('Sunucu 127.0.0.1:1313 adresinde dinliyor...')
client, client_port = sock.accept()
print('Bağlantı geldi: (%s:%s)' % client_port)
# Receive request from the client
message = "Toplama sunucusuna hoş geldiniz!"
client.sendall(message.encode())
message = "Lütfen birinci sayıyı girin: "
client.sendall(message.encode())
num1 = client.recv(1024)
message = "Lütfen ikinci sayıyı girin: "
client.sendall(message.encode())
num2 = client.recv(1024)
print('Gelen sayılar: %s ve %s → Sonuç: %s' % (num1.decode(), num2.decode(), int(num1.decode()) + int(num2.decode())))
reply = num1.decode() + ' + ' + num2.decode() + ' = ' + str(int(num1.decode()) + int(num2.decode()))
client.sendall(reply.encode())
# Close the client connection
client.close()
print('İstemci bağlantısı kapatıldı.')