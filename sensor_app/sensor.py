import socket
import time
import random

while True:
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.connect(('server', 5000))
        temp = random.randint(20, 35)
        message = f"Temperature: {temp}C"
        s.send(message.encode('utf-8'))
        s.close()
        print(f"Sent: {message}")
    except:
        print("Server not ready yet...")
    time.sleep(2)