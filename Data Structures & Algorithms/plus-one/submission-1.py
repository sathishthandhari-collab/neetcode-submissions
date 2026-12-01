class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        res = digits.copy()
        reminder = 0

        for i in range(len(digits)-1, -1, -1):
            curdig = digits[i] + reminder + int(i==len(digits)-1)
            res[i] = curdig % 10
            reminder = curdig // 10
            if reminder == 0:
                return res

        return [reminder] + res
        