class Solution:
    def findMin(self, nums: List[int]) -> int:
        
         x=nums.sort()
         print(x)
         return nums[0]