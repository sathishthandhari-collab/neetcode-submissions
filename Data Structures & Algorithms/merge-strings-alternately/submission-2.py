class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        idx = 0
        merged = ""
        length = min(len(word1), len(word2))
        
        # if len(word1) < len(word2):
        #     longest = word2
        # elif len(word1) == len(word2):
        #     longest = None
        # else: longest = word1

        while idx < length:
            merged += word1[idx] + word2[idx]
            idx+=1
        merged = merged + word1[idx:]
        merged = merged + word2[idx:]
        return merged
        # if not longest:
        #     return merged
        # if longest == word1:
        #     return merged + word1[idx:]
        # else:
        #     longest == word2
        #     return merged + word2[idx:]

        
        