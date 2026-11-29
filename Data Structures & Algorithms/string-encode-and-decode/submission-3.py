class Solution:

    def encode(self, strs: List[str]) -> str:
        temp=[]
        for s in strs:
            x=len(s)
            temp.append(str(x))
            temp.append("#")
            temp.append(s)
        return "".join(temp)

    def decode(self, s: str) -> List[str]:
        i=0
        l=[]
        while i < len(s):
            j=i
            while s[j]!="#":
                j+=1
            y=int(s[i:j])
            j+=1
            l.append(s[j:j+y])
            i=j+y
        return l


