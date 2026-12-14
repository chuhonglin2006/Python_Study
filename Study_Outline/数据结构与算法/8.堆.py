"""
堆是一种特殊的完全二叉树，它被存储在一个一维数组中
最小堆 : 任何一个父节点的值，都小于或等于它的左右子节点，这意味着，树的根节点，永远是堆中最小的元素
最大堆 : 任何一个父节点的值，都大于或等于它的左右子节点，根节点是最大的元素
"""
import heapq

'''最小堆'''
nums = [5,7,9,1,3]
heapq.heapify(nums) # 将一个无序的列表转为最小堆 O(n)
# 除了第一个元素是最小值外，后面的顺序并不完全是从小到大，而是满足完全二叉树的父子关系
print(nums)

heapq.heappush(nums,2) # 插入元素 O(log n)
print(nums)

num = heapq.heappop(nums) # 弹出最小元素(heap[0]) O(log n)
print(num,nums)


'''最大堆'''
# 由于其只支持最小堆，所以最大堆需要将存入堆的数字全部乘以 -1
max_heap = []
# 存入5 1 9三个数字
heapq.heappush(max_heap,-5)
heapq.heappush(max_heap,-1)
heapq.heappush(max_heap,-9)
max_val = -heapq.heappop(max_heap) # 此时弹出最小元素，再乘 -1 就得到了最大值 9
print(max_val)