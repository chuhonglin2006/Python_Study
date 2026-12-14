"""
栈是后进先出的结构，像一摞盘子，只能从顶部取放
Python中可以直接使用List实现(append/pop 都在尾部，所以是O(1))
"""

stack = []
stack.append(1)
stack.append(2)
stack.append(3)
print(stack)

num = stack.pop() # 后进先出
print(num)

print(stack)
