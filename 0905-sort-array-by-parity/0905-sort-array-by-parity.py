class Solution(object):
    def sortArrayByParity(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        out = []
        for i in range(len(nums)):
            if nums[i] % 2 == 0:
                out.append(nums[i])
        for i in range(len(nums)):
            if nums[i] %2 != 0:
                out.append(nums[i])
        return out
