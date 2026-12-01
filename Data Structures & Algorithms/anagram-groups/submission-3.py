class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}
        for word in strs:
            sorted_key = "".join(sorted(word))
            if sorted_key not in groups:
                groups[sorted_key] = []
            groups[sorted_key].append(word)
        return list(groups.values())

        # for word in strs:
        #     slots = [0] * 26
        #     for char in word:
        #         slots[ord(char) - ord('a')] += 1
        #     key = tuple(slots)

        #     if key not in groups:
        #         groups[key] = []
        #     groups[key].append(word)
        # return list(groups.values())
