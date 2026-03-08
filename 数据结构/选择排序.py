def select_sort(my_list):
    n=len(my_list)
    for i in range(n-1):
        min_index=i
        for j in range(i+1,n):
            if my_list[j]<my_list[min_index]:
                min_index=j
        if min_index!=i:
            my_list[min_index], my_list[i] = my_list[i], my_list[min_index]
my_list=[8,4,0,3,5]
print(f'排序前{my_list}')

select_sort(my_list)
print(f'排序后{my_list}')
