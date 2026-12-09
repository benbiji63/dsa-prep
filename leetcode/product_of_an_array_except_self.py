class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        result = [1]*n
        prefix = 1
        postfix = 1
        for i in range(n):
            result[i]*=prefix
            prefix*=nums[i]
            result[n-i-1]*=postfix
            postfix*=nums[n-i-1]
        return result