# Last updated: 12/28/2026, 3:15:48 AM
1class Solution(object):
2    def maxProduct(self, nums):
3        nums.sort()
4        n =len(nums)
5        return(nums[n-1]-1)*(nums[n-2]-1)
6        