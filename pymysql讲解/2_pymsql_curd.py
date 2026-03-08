# 案例：pymysql操作数据表，curd操作
import pymysql
# 细节：在执行增删改的操作时记得提交事务
def demo01_增():
    # 1.获取连接对象
    conn=pymysql.connect(host='localhost',port=3306,user='root',passwd='123456',database='day03',charset='utf8')
    # 2.根据连接对象，获取游标对象
    cursor=conn.cursor()
    # 3.执行SQL语句，获取结果集
    sql="insert into user values (null,'xiaomi',18);"
    result=cursor.execute(sql)
    # 4.操作结果集
    if result:
        conn.commit()
        print("添加成功")
    else:
        conn.rollback()         # 事务回滚，把数据还原到SQL执行前的状态
        print("添加失败")

    # 5.释放资源
    cursor.close()
    conn.close()
def demo02_删():
# 1.获取连接对象
    conn=pymysql.connect(host='localhost',port=3306,user='root',passwd='123456',database='day03',charset='utf8')
    # 2.根据连接对象，获取游标对象
    cursor=conn.cursor()
    # 3.执行SQL语句，获取结果集
    sql="delete from user where id=1;"
    result=cursor.execute(sql)
    # 4.操作结果集
    if result:
        conn.commit()
        print("删除成功")
    else:
        conn.rollback()         # 事务回滚，把数据还原到SQL执行前的状态
        print("删除失败")
    # 5.释放资源
def demo03_改():
# 1.获取连接对象
    conn=pymysql.connect(host='localhost',port=3306,user='root',passwd='123456',database='day03',charset='utf8')
    # 2.根据连接对象，获取游标对象
    cursor=conn.cursor()
    # 3.执行SQL语句，获取结果集
    sql="update user set uage=88 where id=2;"
    result=cursor.execute(sql)
    # 4.操作结果集
    if result:
        conn.commit()
        print("修改成功")
    else:
        conn.rollback()         # 事务回滚，把数据还原到SQL执行前的状态
        print("修改失败")
def demo04_查():
# 1.获取连接对象
    conn=pymysql.connect(host='localhost',port=3306,user='root',passwd='123456',database='day03',charset='utf8')
    # 2.根据连接对象，获取游标对象
    cursor=conn.cursor()
    # 3.执行SQL语句，获取结果集
    sql="select * from user;"
    result=cursor.execute(sql)
    # 4.操作结果集
    result1=cursor.fetchall()
    for row in result1:
        print(row)
    # 5.释放资源
    conn.close()
    cursor.close()

if __name__ == '__main__':
    # demo01_增()
    # demo02_删()
    # demo03_改()
    demo04_查()