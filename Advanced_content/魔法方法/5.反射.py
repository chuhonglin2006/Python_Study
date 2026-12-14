"""
Python 反射与动态执行示例。

反射概念:通过字符串形式在运行时动态修改程序的变量，方法及属性的操作
在内存中进行，不会修改实际代码
1.hasattr:输入一个字符串，判断对象是否有这个属性或方法
2.getattr:获取对象属性或方法的引用，若为方法，返回方法的引用，若为属性，返回属性的值，若不存在，抛出异常
3.setatte:动态添加一个属性或方法
4.delattr:动态删除一个属性或方法
"""

def speak():
    """用于演示动态挂载到对象或类上的普通函数。"""
    print('赖皮')



class Player:
    """保存玩家信息，并提供两个可由字符串名动态调用的方法。"""
    def __init__(self,name,age):
        """保存反射示例开始时的两个实例属性。"""
        # name 和 age 是反射操作会访问、修改或删除的实例属性。
        self.name = name
        self.age = age

    def play_val(self):
        """输出玩家正在玩的游戏，方法本身不返回业务值。"""
        print(f'{self.name}正在打瓦')

    def play_pubg(self):
        """第二个动态调用候选方法。"""
        print(f'{self.name}正在打绝地求生')


player_1 = Player('陈志杰',18)
# 执行方法或获得属性值
choice = input('请输入要执行的属性或方法:')
# hasattr可以获得对象身上是否有这个属性或方法，返回bool值
if hasattr(player_1, choice):
    try:
        # getattr引用方法或获取属性(返回方法引用)
        func = getattr(player_1,choice)
        # 调用方法
        func()
    except TypeError:
        print(getattr(player_1,choice))
else:
    print('属性或方法不存在')


# 添加属性
attr = input('请输入要添加的属性名:')
value = input('请输入属性值:')
setattr(player_1,attr,value)
print(player_1.__dict__)


# 删除属性
choice = input('请输入要删除的属性:')
if hasattr(player_1,choice):
    delattr(player_1,choice)
    print('删除成功')
else:
    print('属性不存在')
print(player_1.__dict__)


# 添加方法
choice = input('请输入要添加的方法名:')
# 通过choice指向实际绑定的函数
setattr(player_1,choice,speak)
getattr(player_1,choice)()
print(dir(player_1))


# 删除方法
choice = input('请输入要删除的方法:')
if hasattr(Player,choice):
    delattr(Player,choice)
else:
    print('方法不存在')
print(dir(player_1))


# eval()将普通的字符串转为py代码来执行
x = 10
def func():
    # eval会返回值(只能接收简单的表达式)
    y = 20
    a = eval('x+y')
    print(x,y)
    print(a)

    b = eval('x+y',{'x':1,'y':2})
    print(x,y)
    print(b)

    c = eval('x+y',{'x':1,'y':2},{'x':3,'y':4})
    print(x,y)
    print(c)


func()

# exec不会返回值(可以接收复杂的表达式)
x = 10
ns = {}
# exec 在这里按 globals() 查找 x，并把新变量 d 写入独立的 ns 字典。
exec('d = x + x', globals(), ns)
print(ns['d'])

e = '[1,2,3,4,5]'  # e 此时仍是普通字符串，不是列表。
print(type(e))
print(type(eval(e)))  # eval 返回表达式的值，因此这里把字符串解析成 list。

