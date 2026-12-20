import socket

HOST = "0.0.0.0"  # 等同 INADDR_ANY，接收所有網卡連線
PORT = 8700

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_sock:
    server_sock.bind((HOST, PORT))
    server_sock.listen(5)
    print(f"Server listening on port {PORT}...")

    conn, addr = server_sock.accept()
    with conn:
        print(f"Connected by {addr}")
        while True:
            # 1. 先收 Client 傳來的訊息
            data = conn.recv(1024)
            if not data:
                print("Client disconnected.")
                break
            msg = data.decode("utf-8")
            print(f"Client: {msg}")
            if msg.lower() == "exit":
                break

            # 2. 從鍵盤輸入要回覆的訊息
            reply = input("Server: ")
            conn.sendall(reply.encode("utf-8"))
            if reply.lower() == "exit":
                break