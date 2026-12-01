class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        res = 0
        cur_sum = 0
        prefix_counts = {}
        for num in nums:
            cur_sum += num
            if cur_sum == k:                            # Handles chopping off nothing
                res += 1
            res += prefix_counts.get(cur_sum - k, 0)  
            prefix_counts[cur_sum] = 1 + prefix_counts.get(cur_sum, 0)  # Handles choppin
        return res