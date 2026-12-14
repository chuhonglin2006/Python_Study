# Python的list本质是一个动态数组:底层是一段连续的内存，当容量不够时会自动扩容

arr = [1,2,3,4,5]

num = arr[1] # O(1) 直接内存偏移计算

arr.append(6) # O(1)均摊 偶尔触发扩容是O(n)

arr.insert(0,0) # O(n) 后面所有的元素需要整体后移

arr.pop() # 尾部 O(1)
arr.pop(0) # 头部 O(n) 前面所有元素要整体前移

print(3 in arr) # O(n) 需要逐个比较
