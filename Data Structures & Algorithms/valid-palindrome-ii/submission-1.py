class Solution:
    def validPalindrome(self, s: str) -> bool:
        # s = "".join(c.lower() for c in s if c.isalnum())
        # return s == s[::-1]

        l, r = 0, len(s) -1

        while r > l:
            if s[l].lower() != s[r].lower():
                skip_l = s[l+1:r+1]
                skip_r = s[l:r]
                return skip_l == skip_l[::-1] or skip_r == skip_r[::-1]

            r -= 1
            l += 1

        return True