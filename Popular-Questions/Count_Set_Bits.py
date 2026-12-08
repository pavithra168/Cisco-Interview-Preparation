class Solution:
    def setBits(self, n):
        # code here
        binary=bin(n)[2:]
        sums=binary.count('1')
        return sums
