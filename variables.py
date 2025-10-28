# Local variables (Within a function) and global variables (outside a fucntion)
# a = 6
# def my_func():
#     global a
#     a = a + 2
#     print(a)
# def sec_func():
#     print(a)
# my_func()
# my_func()
# my_func()

a = 5
def my_func():
    a = 2
    a = a + 1
    print(a)

my_func()
my_func()
my_func()
