import socket
socket_serve=socket.socket()
socket_serve.bind(("localhost",8890))
#监听端口
socket_serve.listen(1)
#等待客户端链接
con,address=socket_serve.accept()
print(f"接收到了客户端的链接客户信息是{address}")
while True  :
    data = con.recv(1024).decode("utf-8")
    print(f"客户发来的信息是{data}")
    if data == "exit" :
        break
    msg = input("请输入你要给客户端发送的信息：")
    con.send(msg.encode("utf-8"))
con.close()


