"""
二叉树每个节点最多有两个子节点(左，右)
节点 : 树的基本单元，包含数据本身以及指向左右子节点的引用
根节点 : 树的最顶端，整棵树的入口
叶子节点 : 没有子节点的节点(左右子节点都为空)
高度/深度 : 从根节点走到最底端叶子节点的最长路径
"""


'''定义一个节点'''
class TreeNode:
    def __init__(self,val=0,left=None,right=None):
        self.val = val # 节点存储的值
        self.left = left # 指向左子树的引用
        self.right = right # 指向右子树的引用

'''二叉树搜索'''
"""
二叉树搜索在普通二叉树上增加了一个强大的规则 :
1.左子树上所有节点的值 < 根节点的值
2.右子树上所有节点的值 > 根节点的值
这个规则使其在查找数据时极高效，每次查找都能排除一半的数据，时间复杂度为O(log n)、
但在最坏情况下(节点全往右边，退化成链表)，时间复杂度为O(n)
"""

'''深度优先搜索(DFS)'''
# 1.前序遍历(根 -> 左 -> 右)
def preorder_traversal(node):
    if not node:
        return
    print(node.val,end = '') # 访问根节点
    preorder_traversal(node.left) # 遍历左子树
    preorder_traversal(node.right) # 遍历右子树

# 2.中序遍历(左 -> 根 -> 右)
def inorder_traversal(node):
    if not node:
        return
    inorder_traversal(node.left) # 遍历左子树
    print(node.val,end = '') # 访问根节点
    inorder_traversal(node.right) # 遍历右子树

# 3.后序排序(左 -> 右 -> 根)
def postorder_traversal(node):
    if not node:
        return
    postorder_traversal(node.left) # 遍历左子树
    postorder_traversal(node.right) # 遍历右子树
    print(node.val, end='')  # 访问根节点









