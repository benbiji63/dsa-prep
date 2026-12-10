class Solution:
    def findMin(self, nums: list[int]) -> int:
        left, right = 0, len(nums) - 1
        if len(nums) == 1:
            return nums[0]
        while left <= right:
            m = (left + right) // 2
            if nums[m] < nums[left]:
                if nums[m - 1] > nums[m]:
                    return nums[m]
                else:
                    right = m - 1
            else:
                if nums[m - 1] > nums[m]:
                    return nums[m]
                elif nums[m] > nums[right]:
                    left = m + 1
                else:
                    right = m - 1


class OptimalSolution:
    def findMin(self, nums: list[int]) -> int:
        left, right = 0, len(nums) - 1

        while left < right:
            m = (left + right) // 2

            # If mid element is greater than the rightmost element,
            # the minimum must be to the right of m.
            if nums[m] > nums[right]:
                left = m + 1
            # Otherwise, the minimum is at m or to the left of m.
            else:
                right = m

        return nums[left]
