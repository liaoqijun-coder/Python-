# 先定义用户评论函数，在不改变代码的前提下，先检查用户登录在输入验证码验证
# 1.定义装饰器
def check_login(fn_obj):
    def fn_inner():
        print("你正在登录中...")
        fn_obj()
    return fn_inner
def check_code(fn_obj):
    def fn_inner():
        print("正在检查验证码是否正确")
        fn_obj()
    return fn_inner



# 2.定义原函数
# @check_login
# @check_code
def comment():
    print("你可以评论了")


comment=check_login(comment)
comment=check_code(comment)
comment()
