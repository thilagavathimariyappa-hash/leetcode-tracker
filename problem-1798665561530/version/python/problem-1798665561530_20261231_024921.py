# Last updated: 12/31/2026, 2:49:21 AM
1class Solution:
2    def lengthOfLongestSubstring(self, s):
3
4        seen = set()
5        left = 0
6        maximum = 0
7
8        for right in range(len(s)):
9
10            while s[right] in seen:
11                seen.remove(s[left])
12                left += 1
13
14            seen.add(s[right])
15
16            maximum = max(maximum, right - left + 1)
17
18        return maximum