class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        minv = min(nums)
        maxv = max(nums)
        size = maxv - minv +1 

        holes = [0] * size
        res = []

        for i in nums:
            holes[i-minv] += 1

        x = 0

        for count in range(size):
            while holes[count] > 0:
                holes[count] -= 1
                res.append(count + minv)
        return res
