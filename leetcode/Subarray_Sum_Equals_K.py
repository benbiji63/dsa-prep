from collections import defaultdict
from typing import List

class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        seen = defaultdict(int)
        seen[0] = 1
        no_of_subsequences = 0
        total_sum = 0
        for num in nums:
            total_sum += num
            target = total_sum - k
            no_of_subsequences += seen[target]
            seen[total_sum] += 1
        return no_of_subsequences
