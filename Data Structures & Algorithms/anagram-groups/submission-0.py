class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        strs = sorted(strs,key=len)
        
        anagrams = {}

        for i in strs:

            key = ''.join(sorted(i))
            if key not in anagrams.keys():
                anagrams[key] = []
            
            anagrams[key].append(i)

        return list(anagrams.values())