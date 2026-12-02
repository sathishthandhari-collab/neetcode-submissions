class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        k = 1  # Next position to write a new unique element

        for r in range(1, len(nums)):
            if nums[r] != nums[k - 1]:
                nums[k] = nums[r]
                k += 1

        return k