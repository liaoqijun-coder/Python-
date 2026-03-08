"""
客户端开发流程：
    #1.创建客户器端Socket对象,指定：地址族，协议
    #2.绑定要连接到的服务器端的IP地址，端口号，元组方式
    #3.接受服务器段传过来的消息
    #4.给服务器端回复消息
    #5.释放资源
"""
import socket
# 1.创建客户器端Socket对象,指定：地址族，协议
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
# 2.绑定要连接到的服务器端的IP地址，端口号，元组方式
client_socket.connect(('127.0.0.1', 8080))
# 3.接受服务器段传过来的消息
data_bys=client_socket.recv(1024)
data=data_bys.decode()
print(f"服务器端发来的消息是{data}")
# 4.给服务器端回复消息
infor=input("请输入要给服务器端回复的消息：")

client_socket.send(infor.encode())
# 5.释放资源
client_socket.close()