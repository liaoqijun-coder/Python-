# 0.导包
import pymysql

# 1.获取连接对象。
conn=pymysql.connect(host='localhost',user='root',password="123456",port=3306,database="day03",charset="utf8")
# 2.根据连接对象获取游标对象
cursor=conn.cursor()
# 3.执行SQL语句，获取结果集
sql="show tables;"
result=cursor.execute(sql)
print(f"共有{result}受到影响")
result2=cursor.fetchall()
print(f"查询的结果是{result2}")
# 4.关闭游标和数据库连接，释放资源
cursor.close()
conn.close()