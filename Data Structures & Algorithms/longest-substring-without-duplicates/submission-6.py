class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        last_idx = {}
        start = 0
        res = 0

        for end in range(len(s)):
            char = s[end]
            # If char was seen before, ensure start doesn't move backward
            if char in last_idx:
                start = max(start, last_idx[char] + 1)
            
            res = max(res, end - start + 1)
            last_idx[char] = end

        return res