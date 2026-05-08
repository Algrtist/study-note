import socket

import sys

# sys.argv[0] 是脚本名，[1]=host, [2]=port, [3]=filename
host = sys.argv[1]
port = int(sys.argv[2])
filename = sys.argv[3]

serverSocket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
print("Connecting to server...")
serverSocket.connect((host, port))
print("Connected to server.\r\n")
request = "GET " + filename + " HTTP/1.1\r\n"+host+"\r\n\r\n"
serverSocket.send(request.encode())
fileFromeServer = serverSocket.recv(1024).decode()
print(fileFromeServer)
serverSocket.close()