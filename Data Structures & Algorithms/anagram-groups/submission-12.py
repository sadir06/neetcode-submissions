from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        """
        Given an array of strings, group all of the anagrams together into multiple sublists, returning the output in any order.
        """
        store = defaultdict(list)
        for s in strs:
            counts = [0] * 26
            for c in s: 
                counts[ord(c) - ord("a")] += 1
            store[tuple(counts)].append(s)
        return list(store.values())
