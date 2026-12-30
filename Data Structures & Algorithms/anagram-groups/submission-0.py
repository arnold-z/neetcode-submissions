class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}
        # find frequency map of each word
        for word in strs:
            freq = {}
            for char in word:
                freq[char] = freq.get(char, 0) + 1
            signature = tuple(sorted(freq.items()))
            groups.setdefault(signature, []).append(word) # setdefault() gets signature key from groups, if not present just get []
        # based on frequency map, add to corresponding list
        return list(groups.values())