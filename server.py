import socket
from cryptography.fernet import Fernet

# Generate a key (do this only once)
key = Fernet.generate_key()
fernet = Fernet(key)

print(f"[KEY] Share this key with the client: {key.decode()}")

# Create server
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("0.0.0.0", 5000))
server.listen(1)

print("[SERVER] Waiting for connection...")
conn, addr = server.accept()
print(f"[SERVER] Connected to {addr}")

while True:
    data = conn.recv(1024)
    if not data:
        break
    try:
        decrypted = fernet.decrypt(data).decode()
        print(f"[Client]: {decrypted}")
    except:
        print("[ERROR] Unable to decrypt the message.")

