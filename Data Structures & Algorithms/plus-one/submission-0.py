class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        int_ = int("".join(str(x) for x in digits)) + 1

        result = list(map(int, str(int_)))

        return result

        