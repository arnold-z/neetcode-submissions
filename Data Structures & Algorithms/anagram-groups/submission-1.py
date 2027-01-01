class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)
        # for each word, sort and add to map with sorted word as key and word as sublist
        for word in strs:
            sortedWord = ''.join(sorted(word))
            res[sortedWord].append(word)
        return list(res.values())