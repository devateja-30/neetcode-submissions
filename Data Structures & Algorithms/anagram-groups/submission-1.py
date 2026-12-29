class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = {}
        for j in strs:
            i = "".join(sorted(list(j)))
            if i in result.keys():
                result[i] = result[i]+[j]
            else:
                result[i] = [j]
        return (list(result.values()))