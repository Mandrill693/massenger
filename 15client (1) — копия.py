import socket
import threading

def recieve_messages(client_socket):
    while True:
        try:
            data = client_socket.recv(1024)
            if not data:
                print('\nСоединение с сервером разорвано. Нажмите Enter для выхода.')
                client_socket.close()  
                break
            print('\nRecieved:', data.decode('utf-8'))
        except:
            print('\nПотеряно соединение с сервером. Нажмите Enter для выхода.')
            break

def send_messages(client_socket):
    while True:
        try:
            message = input('Введите сообщение:')
            client_socket.send(message.encode('utf-8'))
        except:
            break

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM) 

try:
    client_socket.connect(('127.0.0.1', 5000))
except:
    print("Не удалось подключиться к серверу.")
    exit()


receive_thread = threading.Thread(target=recieve_messages, args=(client_socket,), daemon=True)
receive_thread.start()


send_messages(client_socket)


client_socket.close()