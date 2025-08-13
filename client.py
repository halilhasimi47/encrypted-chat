import socket
from cryptography.fernet import Fernet

# Server IP and the shared key from the server
SERVER_IP = "127.0.0.1"  # Replace with your server's IP
KEY = b"W36IHZTN7H2f0XmEKCoR8h0_t_79gqK8Mtuq4O34ovs="  # Paste the key from the server here

fernet = Fernet(KEY)

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((SERVER_IP, 5000))

print("[CLIENT] Type a message. Type 'exit' to quit.")

while True:
    msg = input("> ")
    if msg.lower() == "exit":
        break
    encrypted = fernet.encrypt(msg.encode())
    client.sendall(encrypted)

client.close()
