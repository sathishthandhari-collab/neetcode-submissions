class Solution:
    def isPalindrome(self, s: str) -> bool:
        # s = "".join(c.lower() for c in s if c.isalnum())
        # return s == s[::-1]

        l, r = 0, len(s) -1

        while r > l:
            
            while l<r and not s[r].isalnum():
                r -= 1
            while l<r and not s[l].isalnum():
                l += 1
            if s[l].lower() != s[r].lower():
                return False

            r -= 1
            l += 1

        return True