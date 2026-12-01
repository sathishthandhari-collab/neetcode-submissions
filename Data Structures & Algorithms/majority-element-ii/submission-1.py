class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        res = []
        count = 0
        for num in nums:
            if num not in res:
                if nums.count(num) > (len(nums))/3:
                    res.append(num)
        return res