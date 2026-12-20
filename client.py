import socket

SERVER_IP = "127.0.0.1"
PORT = 8700

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_sock:
    client_sock.connect((SERVER_IP, PORT))
    print("Connected to server! Type 'exit' to quit.")

    while True:
        # 1. 先從鍵盤輸入並傳送
        msg = input("Client: ")
        client_sock.sendall(msg.encode("utf-8"))
        if msg.lower() == "exit":
            break

        # 2. 等待接收 Server 回覆
        data = client_sock.recv(1024)
        if not data:
            print("Server disconnected.")
            break
        reply = data.decode("utf-8")
        print(f"Server: {reply}")
        if reply.lower() == "exit":
            break