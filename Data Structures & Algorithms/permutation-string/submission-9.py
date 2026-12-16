class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        count_s1 = {}
        window_count = {}
        # matches = 
        for i in range(len(s1)):
            count_s1[s1[i]] = 1 + count_s1.get(s1[i], 0)
            window_count[s2[i]] = 1 + window_count.get(s2[i], 0)

        if count_s1 == window_count:
            return True

        l = 0
        for r in range(len(s1), len(s2)):
            right = s2[r]
            window_count[right] = 1+window_count.get(right, 0)

            left = s2[l]
            window_count[left] -= 1
            if window_count[left] ==0:
                del  window_count[left]
            l+=1

            if window_count == count_s1:
                return True

        return False
