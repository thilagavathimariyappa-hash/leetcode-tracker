# Last updated: 12/28/2026, 10:15:47 PM
1class Solution:
2    def removeDuplicates(self, nums: list[int]) -> int:
3        if len(nums) == 0:
4            return 0
5        i = 0
6         
7        for j in range(1,len(nums)):
8
9            if nums[j] != nums[i]:
10                i += 1
11                nums[i] = nums[j]
12        return i+1        
13            
14        