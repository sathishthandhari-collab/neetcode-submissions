class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        s1_count = {}
        window_count = {}

        # Build the initial window of size len(s1)
        for i in range(len(s1)):
            s1_count[s1[i]] = 1 + s1_count.get(s1[i], 0)
            window_count[s2[i]] = 1 + window_count.get(s2[i], 0)

        if window_count == s1_count:
            return True

        # Slide the window across the rest of s2
        l = 0
        for r in range(len(s1), len(s2)):
            # 1. Add entering character on the right
            right_char = s2[r]
            window_count[right_char] = 1 + window_count.get(right_char, 0)

            # 2. Remove exiting character on the left
            left_char = s2[l]
            window_count[left_char] -= 1
            if window_count[left_char] == 0:
                del window_count[left_char]  # Must delete zero-count keys!

            l += 1

            # 3. Check if current window matches s1
            if window_count == s1_count:
                return True

        return False