def test():
    print("hello world")
#函数名最为对象演示
function1=test
#调用test()和function()效果一致
test()
print(function1)
function1()
#演示函数名作为实参
def func2(fn):
    fn()
func2(test)