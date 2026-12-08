#Given a sorted array arr[]. Convert it into a Height Balanced Binary Search Tree (BST) and return the root of the BST.

'''
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None
'''

class Solution:
    def sortedArrayToBST(self, arr):
        # code here
        if not arr:
            return None
        mid=len(arr)//2
        root=Node(arr[mid])
        root.left=self.sortedArrayToBST(arr[:mid])
        root.right=self.sortedArrayToBST(arr[mid+1:])
        return root
