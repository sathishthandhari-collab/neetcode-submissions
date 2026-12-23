class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {')':'(', ']':'[', '}':'{'}
        stack = []

        if  len(s) % 2 != 0:
            return False
        for brac in s:
            if brac in pairs:
                if not stack or stack[-1] != pairs[brac]:
                    return False
                stack.pop()
            else:
                stack.append(brac)
        return not stack
        