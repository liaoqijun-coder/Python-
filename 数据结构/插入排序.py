"""
[5,2,8,3,9]
第一轮：2 5（0，1） -->[2,5,8,3,9]]
第二轮：8 5（2，1） 8 2（2，0） -->[2,5,8,3,9]
第三轮：3 8（3，）  3 5  3 2 -->[2,3,5,8,9]
第四轮：9 8  9 5  9 3  9 2  -->[2,3,5,8,9]
"""
def insert_sort(my_list):
    n=len(my_list)
    for i in range(1,n):
        for j in range(i,0,-1):
            if my_list[j]<my_list[j-1]:
                my_list[j],my_list[j-1]=my_list[j-1],my_list[j]
            else:
                break
my_list=[8,4,0,3,5]
print(f'排序前{my_list}')

insert_sort(my_list)
print(f'排序后{my_list}')
