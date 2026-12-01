class Solution:
    def myPow(self, x: float, n: int) -> float:
        res = 0
        def helper(x, n):
            if n ==0:
                return 1
            if n == 1:
                return x

            return helper(x*x, n//2) if n % 2 ==0 else x * helper(x * x, n//2)

        return helper(x,n) if n>= 0 else 1/helper(x, abs(n))