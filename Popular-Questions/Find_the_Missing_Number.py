#Given an array arr[] of size n - 1 containing distinct integers in the range [1, n]. The array represents a permutation of the integers from 1 to n with exactly one element missing.
#Find and return the missing element.

class Solution:
    def missingNum(self, arr: list[int]) -> int:
        # code here
        n=len(arr)+1
        total=n*(n+1)//2
        sums=sum(arr)
        return total-sums
