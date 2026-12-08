#Given an array arr[] of positive integers.The task is to complete the insertsort() function which is used to implement Insertion Sort.

class Solution:
    def insertionSort(self, arr):
        # code here
        for j in range(1,len(arr)):
            key=arr[j]
            i=j-1
            while i>=0 and arr[i]>key:
                arr[i+1]=arr[i]
                i-=1
            arr[i+1]=key
        return arr
            
