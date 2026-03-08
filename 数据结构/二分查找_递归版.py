def binary_search(my_list,item):
    n=len(my_list)
    if n==0:
        return False
    mid=n//2


    if my_list[mid]==item:
        return True
    elif my_list[mid]<item:
        return binary_search(my_list[mid+1:],item)
    else:
        return binary_search(my_list[:mid],item)
    return False


my_list=[1,5,7,9,22,55,87,100]

print(binary_search(my_list,0))