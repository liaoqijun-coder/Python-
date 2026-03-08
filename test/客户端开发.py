import socket
socket_client=socket.socket()
socket_client.connect(("localhost",8890))
while True:
    msg=input("请输入要发送的信息：").encode("utf-8")
    if msg=="exit":
        break
    socket_client.send(msg)
    data_client=socket_client.recv(1024).decode("utf-8")
    print(data_client)
socket_client.close()







