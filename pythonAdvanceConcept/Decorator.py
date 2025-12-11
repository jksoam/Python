def hello():
    print("Hello, World!")

def jk_hello_decorator(func):
    def wrapper():
        print("Hello from the decorator!")
        func()
        print("Goodbye from the decorator!")
    return wrapper
# f = jk_hello_decorator(hello)
# f()

@jk_hello_decorator
def hello2():
    print("Hello, World! from hello2")
hello2()