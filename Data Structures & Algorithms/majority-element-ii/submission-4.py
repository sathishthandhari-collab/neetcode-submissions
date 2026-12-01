class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        seen = defaultdict(int)
        compare = len(nums)/3
        for num in nums:
            if num not in seen:
                seen[num] = 0
            seen[num] += 1
        return [num for num in seen if seen[num]> compare]
