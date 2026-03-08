import os
def file_recursion(path):
    file_list=[]
    if os.path.exists(path):
        for f in os.listdir(path):
            new_path = path + '/' + f
            if os.path.isdir(new_path):
                file_list+=file_recursion(new_path)
            else:
                file_list.append(new_path)

    else:
        print(f"路径不存在{path}")
        return []

    return file_list

if __name__ == '__main__':
    print(file_recursion('D:/test1'))