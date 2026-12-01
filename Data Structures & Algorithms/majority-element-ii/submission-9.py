class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        element1 = element2 = None
        count1 = count2 = 0

        for n in nums:
            if element1 == n:
                count1 += 1
            elif element2 == n:
                count2 += 1
            elif count1 == 0:
                element1 = n
                count1 = 1
            elif count2 == 0:
                element2 = n
                count2 = 1
            else:
                count1 -= 1
                count2 -= 1

        count1 = count2 = 0
        for n in nums:
            if n == element1:
                count1 += 1
            
            if n == element2:
                count2 += 1
        
        resp = []
        if count1 > len(nums) // 3:
            resp.append(element1)
        if count2 > len(nums) // 3:
            resp.append(element2)

        return resp
