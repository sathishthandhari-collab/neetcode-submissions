class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        seen = {}

        for num in nums:
            if num not in seen:
                seen[num] = 0
            else:
                seen[num] +=1
        return max(seen, key=seen.get)