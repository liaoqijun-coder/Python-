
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
# 3.读取文件数据，并将数据发送到服务端
with open("D:/test1/test1.txt","rb") as f_src:
    # 思路一：一次性读取全部
    # data=f_src.read()
    # client_socket.send(data)
    #思路二：循环读取数据，一次发送一部分，然后发送给服务器
    while True:
        data=f_src.read(8192)
        # 判断是否读取完毕
        if len(data) <= 0:
            break
        client_socket.send(data)



# 5.释放资源
client_socket.close()