#Given the root of a Binary Tree, your task is to return its Level Order Traversal.

from collections import deque
''' Structure of Binary Tree Node
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None
'''

class Solution:
    def levelOrder(self, root):
      if root is None:
        return []
      q=deque()
      result=[]
      q.append(root)
      while q:
        node=q.popleft()
        result.append(node.data)
        if node.left:
          q.append(node.left)
        if node.right:
          q.append(node.right)
      return result
