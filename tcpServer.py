from socket import *
import threading

serverPort = 12000
serverSocket = socket(AF_INET, SOCK_STREAM)
serverSocket.bind(("localhost",serverPort))
serverSocket.listen(1)
print("The server is ready to receive")

def handle_client(connectionSocket):
    while True:
        try:
            clientMessage = connectionSocket.recv(1024).decode()
            if not clientMessage:
                break
            print("From Client: ", clientMessage)
        except:
            break

while True:
    connectionSocket, addr = serverSocket.accept()

    # create thread to receive messages from client
    threading.Thread(target=handle_client, args=(connectionSocket,), daemon=True).start()

    # main thread to send messages to client
    print("Connection Successful! Type a message and press enter to send it to the client.")
    while True:
        sentence = input()
        connectionSocket.send(sentence.encode())

