# Last updated: 12/30/2026, 9:51:45 PM
1class Solution:
2    def longestPalindrome(self, s):
3        result = ""
4
5        for i in range(len(s)):
6
7            left = i
8            right = i
9
10            while left >= 0 and right < len(s) and s[left] == s[right]:
11
12                if right - left + 1 > len(result):
13                    result = s[left:right+1]
14
15                left -= 1
16                right += 1
17
18            left = i
19            right = i + 1
20
21            while left >= 0 and right < len(s) and s[left] == s[right]:
22
23                if right - left + 1 > len(result):
24                    result = s[left:right+1]
25
26                left -= 1
27                right += 1
28
29        return result