class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dic={}
        for x in nums:
            if x not in dic:
                dic[x]=1
            dic[x]+=1
        l= sorted(dic.items(),key=lambda x:x[1],reverse=True)
        temp=[]
        for i in range(k):
            temp.append(l[i][0])
        return temp
        