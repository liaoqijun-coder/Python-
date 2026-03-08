
def bubblesort(my_list):
    #外层循环控制轮数,内层循环控制每轮的次数
    n=len(my_list)
    for i in range(n-1):

        count=0
        print(f"第{i}轮")
        for j in range(n-1-i):
            if my_list[j]>my_list[j+1]:
                count+=1
                my_list[j],my_list[j+1]=my_list[j+1],my_list[j]
        if count==0:
            break

my_list=[1,6,3,4,5]
print(f'排序前{my_list}')

bubblesort(my_list)
print(f'排序后{my_list}')



