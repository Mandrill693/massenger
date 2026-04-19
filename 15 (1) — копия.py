import threading
import socket

lock = threading.Lock()
clients = []

def server_thr(client_socket, client_address):
    print(f"Клиент {client_address} присоеденился")

    try:
        client_socket.send("Добро пожаловать в чат!".encode("utf-8"))
    except:
        pass
   
    with lock:
        for c in clients:
            if c != client_socket:
                try:
                    c.send(f"\nУчастник {client_address} присоединился к чату.".encode("utf-8"))
                except:
                    pass

    while True:
        try:
            data = client_socket.recv(1024)
            if not data:
                break
            message = data.decode("utf-8")
            print(f"{client_address} Говорит: {message}")
            
      
            with lock:
                for c in clients:
                    if c != client_socket:
                        try:
                            c.send(f"\n[{client_address[0]}:{client_address[1]}]: {message}".encode("utf-8"))
                        except:
                            pass
        except:
            break

    with lock:
        if client_socket in clients:
            clients.remove(client_socket)
    client_socket.close()
    print(f"Пользователь {client_address} отключился")
    

    with lock:
        for c in clients:
            try:
                c.send(f"\nУчастник {client_address} покинул чат.".encode("utf-8"))
            except:
                pass


socket_server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
socket_server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)  
socket_server.bind(("127.0.0.1", 5000)) 
socket_server.listen()
print("Сервер запущен и ждет клиента")

while True:
    clients_socket, client_address = socket_server.accept()
    with lock:
        clients.append(clients_socket)
  
    th = threading.Thread(target=server_thr, args=(clients_socket, client_address), daemon=True).start()





