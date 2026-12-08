#Given an input stream arr[] and a number k. Find the Kth largest element (not Kth largest unique element) after insertion of each element in the stream.

import heapq
class Solution:
    def kthLargest(self, arr, k):
        # code here 
        nums=[]
        result=[]
        for i in arr:
            if len(nums)<k:
                heapq.heappush(nums,i)
            else:
                if i>nums[0]:
                    heapq.heapreplace(nums,i)
            
            if len(nums)<k:
                result.append(-1)
            else:
                result.append(nums[0])
        return result
