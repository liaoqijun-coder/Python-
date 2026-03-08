"""
服务器端开发流程：
   #1.创建服务器端Socket对象,指定：地址族，协议
   #2.绑定IP地址，端口号，元组方式
   #3.设置最大监听数
   #4.开启监听，等待客户端建立连接，放回元组：（负责和客户端交互的socket，客户端的IP信息）
   #5.给客户端发送信息
   #6.等待客户端的回执信息
   #7.释放资源
"""
import socket
# 1.创建服务器端Socket对象,指定：地址族，协议
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
# 2.绑定IP地址，端口号，元组方式
server_socket.bind(('127.0.0.1', 8080))
# 3.设置最大监听数
server_socket.listen(5)
# 4.开启监听，等待客户端建立连接，放回元组：（负责和客户端交互的socket，客户端的IP信息）
print("等待客户端连接.....")
client_socket,client_infor=server_socket.accept() # 返回(socket对象,客户端的IP地址)
print("已经连接上啦！")
# 5.给客户端发送信息
infor=input("请输入客户端要发送的信息：")
client_socket.send(infor.encode())
# 6.等待客户端的回执信息
receive=client_socket.recv(1024)
print(f"客户端发来的信息是：{receive.decode()}")
# 7.释放资源

client_socket.close()

# 8.设置端口号重用，即：当服务端结束以后，会自动释放端口号
# 参数一：代表当前的socket对象，这里是server_socket
# 参数二：代表是否允许端口号复用，即：选项名，reuse address
# 参数三：选项值， True：允许，False,不允许
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 0)