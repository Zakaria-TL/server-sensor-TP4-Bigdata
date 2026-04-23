import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(('0.0.0.0', 5000))
server.listen(5)

print("Server is listening on port 5000...")

while True:
    client, addr = server.accept()
    data = client.recv(1024).decode('utf-8')
    print(f"Received data from Sensor: {data}")
    client.close()