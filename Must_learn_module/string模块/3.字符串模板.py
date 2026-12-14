from string import Template


"""
string.Template
是 string 模块提供的一种简单、安全的字符串模板机制，特别适合用于用户提供的模板字符串，
比 str.format() 和 f-string 更安全，因为它不执行任意代码。
"""

# 创建模板

temp = Template('Hello $name! You Are $age Yeras Old')

# 替换变量
result = temp.substitute(name='Mike',age=18)
print(result)


# 使用字典传参
data = {'name':'Lily','age':20}
result = temp.substitute(data)
print(result)

# substitute() 方法在缺少变量时会抛出 KeyError 异常。
# 如果希望在缺少变量时保持占位符不变，可以使用 safe_substitute() 方法
data_2 = {'name':'Lily'}
result = temp.safe_substitute(data_2)
print(result)



print('-'*50)



# 自定义Template类
"""
可以通过继承 Template 类并重写类属性来自定义模板语法：
delimiter：占位符分隔符，默认是 $
idpattern：变量名的正则表达式模式
"""


class MyTemplate(Template):
    delimiter = '*'
    idpattern = r'[a-z_][a-z0-9_]*'

t_1 = MyTemplate('Hello *user')
print(t_1.substitute(user='Dav'))





























