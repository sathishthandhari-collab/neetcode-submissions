class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        in1 =0
        in2 = 0
        for s in num1:
            in1 = in1 *10 + (ord(s) -48)
        for s in num2:
            in2 = in2 *10 + (ord(s) -48)
        return str(in1 * in2)