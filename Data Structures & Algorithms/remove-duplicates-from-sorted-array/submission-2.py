class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        z = []
        l, r = 0, 0
        while l < len(nums):
            if nums[l] not in z:
                z.append(nums[l])
                l += 1
            else: 
                del nums[l]
        k = len(nums)
        return k 
