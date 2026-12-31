# Last updated: 12/30/2026, 9:19:07 PM
1class Solution:
2    def reverseString(self, s):
3        left = 0
4        right = len(s)-1
5
6        while left < right:
7            s[left],s[right] = s[right],s[left]
8
9            left+=1
10            right-=1