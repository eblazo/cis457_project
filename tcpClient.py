from socket import *
import threading

serverName = "localhost"
serverPort = 12000
clientSocket = socket(AF_INET, SOCK_STREAM)
clientSocket.connect((serverName, serverPort))

def receive_messages():
    while True:
        try:
            response = clientSocket.recv(1024)
            if not response:
                break
            print("From Server: ", response.decode())
        except:
            break

    # create new thread to receive messages from server
threading.Thread(target=receive_messages, daemon=True).start()

# main thread to send messages to server
print("Connection Successful! Type a message and press enter to send it to the server.")
while True:
    sentence = input()
    clientSocket.send(sentence.encode())
