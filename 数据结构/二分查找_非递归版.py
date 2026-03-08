def binary_search(my_list,item):
    n=len(my_list)
    #记录开始索引，和结束索引
    start=0
    end=n-1
    while start<=end:
        mid=(start+end)//2
        if my_list[mid]==item:
            return True
        if my_list[mid]<item:
            start=mid+1
        if my_list[mid]>item:
            end=mid-1
    return False
my_list=[1,5,7,9,22,55,87,100]

