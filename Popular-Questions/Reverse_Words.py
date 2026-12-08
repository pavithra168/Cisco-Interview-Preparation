#Given a string s, reverse the string without reversing its individual words. Words are separated by dots(.).

class Solution:
    def reverseWords(self, s):
        # code here
        words=s.split('.')
        words= [i for i in words if i]
        words.reverse()
        return '.'.join(words)
