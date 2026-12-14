import time

# 时间复杂度与空间复杂度是评价算法好坏的标准
"""
O(1) : 常数阶
O(log n) : 对数阶
O(n) : 线性阶
O(n log n) : 线性对数阶
O(n²) : 平方阶
O(2ⁿ) : 指数阶
增长速度 : O(1) < O(log n) < O(n) < O(n log n) < O(n²) < O(2ⁿ)
"""

# 判断方法

# O(1) : 不管n多大，执行次数固定
def func_1(arr:list):
    return arr[0]
'''
因为list在内存中是连续的，访问arr[0]做的是:起始地址 + 0 ✖ 每个元素大小，
直接跳到指定地址去取值，一步到位，不需要从头挨个找
'''
start_time = time.perf_counter()
func_1([1,2,3,4,5])
end_time = time.perf_counter()
time_1 = end_time - start_time
print(f'O(1)耗时:{time_1:.9f}s')



# O(n) : 循环一次遍历完
def func_2(arr:list):
    count = 0
    for index in arr:
        count += index
    return count
'''
因为arr里面有几个元素这个循环就要执行多少次，每个元素只会被访问一次，如果arr
长度为n，那么这个循环体就会执行n次，所以复杂度为O(n)
'''
start_time = time.perf_counter()
func_2([1,2,3,4,5])
end_time = time.perf_counter()
time_2 = end_time - start_time
print(f'O(n)耗时:{time_2:.9f}s')



# O(n^2) : 双重循环
def func_3(arr:list):
    length = len(arr)
    for i in range(length):
        for j in range(i+1,length):
            if arr[i] == arr[j]:
                return True
    else:
        return False
'''
n个数据，第一个数据要比较n-1次，第二个要比较n-2次....全部加起来大约是 n x n / 2次
忽略掉 /2(常数不影响复杂度等级)，就是n的平方量级
这意味着如果元素的数量翻倍，比较的次数会变为大约4倍，而不是2倍
'''
start_time = time.perf_counter()
func_3([1,2,3,4,5])
end_time = time.perf_counter()
time_3 = end_time - start_time
print(f'O(n^2)耗时:{time_3:.9f}s')



# O(log n) : 每次排除一半数据
def func_4(arr:list,target):
    left = 0
    right = len(arr) -1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid +1
        else:
            right = mid - 1
    return -1
'''
每一次比较，都排除了当前范围的一半，，当剩下元素变为1，意味着 n / 2^k = 1
也就是 2^k = n,解出来 k = log₂n，所以最多比较log₂n 次就能有结果
'''
start_time = time.perf_counter()
func_4([1,2,3,4,5],5)
end_time = time.perf_counter()
time_4 = end_time - start_time
print(f'O(log n)耗时:{time_4:.9f}s')

# 析复杂度时看的是最耗时的那部分代码,循环嵌套几层基本就对应几次方。






