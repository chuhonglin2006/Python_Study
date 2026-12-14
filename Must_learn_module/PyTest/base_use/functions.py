def add_func(a,b):
    return a + b

def divide_func(a,b):
    if b == 0:
        raise ValueError("除数不能为0")
    else:
        return a / b