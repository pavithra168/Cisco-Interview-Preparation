#Given a positive integer n. Return the count of set bits in its binary equivalent.


class Solution:
    def setBits(self, n):
        # code here
        binary=bin(n)[2:]
        sums=binary.count('1')
        return sums
