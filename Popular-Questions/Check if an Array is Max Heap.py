#Given an array arr[], determine whether it represents the level-order traversal of a valid max heap. Return true if it does; otherwise, return false.

class Solution:
    def isMaxHeap(self, arr):
        # code here
        n=len(arr)
        for i in range(n):
            left=2*i+1
            right=2*i+2
            if left<n and arr[i]<arr[left]:
                return False
            if right<n and arr[i]<arr[right]:
                return False
        return True
