"""
链表由一个个‘节点’组成，每个节点存储数据+指向下一个节点的指针。
和数组不一样，链表不需要连续内存，插入删除快，但是访问需要从头遍历
"""


# 单链表实现
class ListNode:
    def __init__(self,val=0,nex=None):
        self.val = val # 存数据
        self.nex = nex # 存‘指向下一个节点’的引用

class LinkedList:
    def __init__(self):
        self.head = None # 记录链表的第一个节点
        self.size = 0 # 记录链表的长度

    def append(self,val):
        """尾部添加,O(n)因为要找到尾节点"""
        new_node = ListNode(val)
        if not self.head: # 1.链表本来是空的
            self.head = new_node
        else: # 2.链表已有节点
            cur = self.head
            while cur.nex: # 一直走到最后一个节点
                cur = cur.nex
            cur.nex = new_node # 把新节点接在最后一个前面
        self.size += 1

    def insert_at_head(self,val):
        """头部插入,O(1)"""
        new_node = ListNode(val)
        new_node.nex = self.head # 新节点指向原来第一个节点
        self.head = new_node # head更新为新节点
        self.size += 1

    def delete(self,val):
        """删除第一个匹配的节点,O(n)"""
        if not self.head:
            return False
        if self.head.val == val: # 1.要删除第一个节点
            self.head = self.head.nex
            self.size -= 1
            return True
        cur = self.head # 2.要删除中间/后面的节点
        while cur.nex:
            if cur.nex.val == val:
                cur.nex = cur.nex.nex
                self.size -= 1
                return True
            cur = cur.nex
        return False

    def to_list(self):
        """转为列表"""
        result = []
        cur = self.head
        while cur:
            result.append(cur.val)
            cur = cur.nex
        return result


ll = LinkedList()
ll.append(1)
ll.append(2)  
ll.append(3)
ll.insert_at_head(0)
print(ll.to_list())
ll.delete(2)
print(ll.to_list())

'''
1.每个节点都只知道下一个是谁，但是不知道整个节点什么样，所以任何操作都需要从第一步开始
2.修改指针时，必须先保存旧的指向关系，在重新赋值，顺序反了会导致链表断裂或丢失节点
3.头部操作是O(1)因为不需要遍历，其它部位操作为O(n)，因为要先走到目标位置
'''














