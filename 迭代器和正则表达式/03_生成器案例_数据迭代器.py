"""
案例：
    已知有歌词文件，对其进行处理，使其能够 按指定条数或者匹数，进行获取

"""
# 铺垫知识： math.ceil() 向上取整，天花板数，即： 比这个数字大的所有数字中，最小的那个整数,
import math
# print(math.ceil(3.0))   #3
# print(math.ceil(3.14))  #4
# print(math.ceil(3.14)) #4
# print(math.ceil(3.14))  #4


# 1. 定义函数，用于获取：处理后的歌词数据，即：生成器对象
def dataset_loader(batch_size):
    """
    :param batch_size:每批次的数据条数
    :return:生成器对象(batch_size条数据)
    """
    # 1.1获取数据：
    with open('./data/jaychou_lyrics.txt', 'r', encoding='utf-8') as scr_f:
        data_list =[i.strip() for i in  scr_f.readlines()]
    # 1.2 计算数据总条数
    data_total = len(data_list)

    # 1.3 根据数据总条数和一批的条数(假设8) 计算总批数
    batch_total=math.ceil(data_total/batch_size)
    # i=0 批时 索引是0-7，做切片时是[0:8]
    # i=1 批时 索引是8-15，做切片时是[8:16]
    # i=2 批时 索引是16-31，做切片时是[16:32]
    # 所以切片[i*batch_size：i*batch_size+batch_size]

    # 1.4生成每批次的数据放到，生成器中
    for i in range(batch_total):
        yield data_list[i*batch_size:i*batch_size+batch_size]


if __name__ == '__main__':
    my_generator=dataset_loader(100)
    print(len(next(my_generator)),next(my_generator))
    print(next(my_generator))