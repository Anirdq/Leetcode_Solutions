class Solution(object):
    def isMonotonic(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        up = True
        down = True
        for i in range(len(nums)-1):
            if nums[i]>nums[i+1]:
                up = False
            if nums[i]<nums[i+1]:
                down = False
        return up or down