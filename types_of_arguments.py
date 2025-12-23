## types of arguments with example
1---postional arguments
def mul_num(x,y):
    return x*y

num1=int(input())
num2=int(input())
print(mul_num(num1,num2))

2--keyword argument
def is_sign_in(email,password):
    return (email,password)

print(is_sign_in(password="teja23",email="teja@123"))

3---default arguments
def flipkart_login_page(name="user"):
    return ("hi " + name)

print(flipkart_login_page())
print(flipkart_login_page("teja"))

4--# variable-length arguments(*args,**kwargs)

# *args
def stu_marks(*args):
    for total in args:
        print(total)
    return("done")

print(stu_marks(23,87,98,71,84,94,84,74,54,84,33))

# **kwargs
# **kwargs
def details(**kwargs):
    return kwargs

print(details(name="teja", state="AP", education="btech"))
