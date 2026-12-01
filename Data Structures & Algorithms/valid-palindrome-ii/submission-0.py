class Solution:
    def validPalindrome(self, s: str) -> bool:
        def ispalindrome(left: int, right: int) -> bool:
            while left < right:
                if s[left] != s[right]:
                    return False
                left+=1
                right-=1
            return True
        l,r = 0, len(s)-1

        while l < r:
            if s[l] != s[r]:
                return ispalindrome(l+1, r) or ispalindrome(l,r-1)

            l+=1
            r-=1
        return True

