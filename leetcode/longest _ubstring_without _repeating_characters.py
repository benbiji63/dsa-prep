class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = right = 0
        window = set()
        longest = 0
        while right < len(s):
            char = s[right]
            while char in window:
                window.remove(s[left])
                left += 1
            window.add(char)
            curr_length = right - left + 1
            if curr_length > longest:
                longest = curr_length
            right += 1
        return longest
