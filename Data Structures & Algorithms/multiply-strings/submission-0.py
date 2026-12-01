class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        numhash = {'0':0,'1':1, '2':2, '3':3, '4':4, '5':5, '6':6, '7':7, '8':8, '9':9}
        in1=0
        in2 = 0
        for s in num1:
            in1 = in1 * 10 + numhash[s]
        for s in num2:
            in2 = in2 * 10 + numhash[s]

        return str(in1 * in2)