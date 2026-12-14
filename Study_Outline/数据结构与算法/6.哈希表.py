"""
哈希表通过哈希函数将Key映射到数组的某个位置，实现平均O(1)的查找、插入、删除
不同的Key可能被映射到同一个位置(哈希冲突)，解决方法:
1.链地址法 : 同一个位置存一个链表/列表，冲突的都挂在这里
2.开放寻址法 : 冲突时按规则寻找下一个空位
"""

# 模拟一个哈希表
class HashMap:
    def __init__(self,size=8):
        self.size = size # 初始化哈希表容量
        self.buckets = [[] for _ in range(size)] # 创建存储空间

    def _hash(self,key):
        # 内部方法
        return hash(key) % self.size # 用于取模，确保计算出来的索引在0--size-1 之间

    def put(self,key,value):
        idx = self._hash(key) # 计算出这个Key应该在哪个空间里面
        bucket = self.buckets[idx] # 将对应的空间取出
        for i,(k,v) in enumerate(bucket): # 遍历整个空间，因为可能其他键值对已经存放在这里了
            if k == key:
                bucket[i] = (key,value) # 覆盖旧的键值对
                return
        bucket.append((key,value)) # 遍历完没有发现相同的key，直接追加到空间末尾

    def get(self,key):
        # 获取指定Key的值
        idx = self._hash(key) # 计算这个Key应该放在哪
        for k,v in self.buckets[idx]: # 直接去对应的空间寻找
            if k == key:
                return v
        raise KeyError(key) # 遍历完不存在直接抛出异常

    def remove(self,key):
        # 删除指定的键值对
        idx = self._hash(key) # 计算这个Key应该放在哪
        bucket = self.buckets[idx] # 将其取出
        for i,(k,v) in enumerate(bucket): # 遍历，寻找目标
            if k == key:
                del bucket[i] # s删除
                return
        raise KeyError(key) # 遍历完不存在直接抛出异常

hashmap = HashMap()
hashmap.put('name','Alice')
hashmap.put('age',18)
print(hashmap.get('name'))
print(hashmap.get('age'))
hashmap.remove('age')
print(hashmap.get('age'))



