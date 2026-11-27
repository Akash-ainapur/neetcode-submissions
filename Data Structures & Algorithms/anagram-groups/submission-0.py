class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        grps={}
        for x in strs:
            key="".join(sorted(x))
            if key not in grps:
                grps[key]=[]
            grps[key].append(x)
        return list(grps.values())
        