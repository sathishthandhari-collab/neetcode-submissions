class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # if not nums:
        #     return 0
        # nums.sort()
        # longest = 1
        # current_streak = 1

        # for i in range(len(nums)):
        #     if nums[i] == nums[i - 1]:
        #         continue
        #     elif nums[i] == nums[i - 1] + 1:
        #         current_streak += 1
        #         longest = max(longest, current_streak)
        #     else:
        #         current_streak = 1
        # return longest
        sett = set(nums)
        longest = 0

        for n in sett:
            if (n-1) not in sett:
                length = 1
                while (n + length) in sett:
                    length += 1
                longest = max(longest, length)
        return longest