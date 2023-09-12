import socket
from _thread import *
import os


def threaded(client_socket, addr):
    print('Connected by :', addr[0], ':', addr[1])
    ff = open('./inpu.txt', "ba")
    while True:
        try:
            data = client_socket.recv(1024)

            if not data:
                print('Disconnected by ' + addr[0], ':', addr[1])
                break

            print('Received from ' + addr[0], ':', addr[1], data.decode())
            ff.write(data)
            os.system("echo '' >>  inpu.txt")

            client_socket.send(data)

        except ConnectionResetError:

            print('Disconnected by ' + addr[0], ':', addr[1])
            break
    ff.close()


HOST = '0.0.0.0'
PORT = 9999

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server_socket.bind((HOST, PORT))
server_socket.listen()

print('server start')

while True:
    print('wait')

    client_socket, addr = server_socket.accept()
    start_new_thread(threaded, (client_socket, addr))

# server_socket.close()
