class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        count={}
        for c in s:
            count[c]=count.get(c,0)+1
        for c in t:
            if c not in count:
                return False 
            count[c]-=1
        return all(v==0 for v in count.values())
print(Solution().isAnagram("qwerty", "qwerty"))


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        count=[0]*26
        for c in s:
            count[ord(c)-ord('a')]+=1
        for c in t:
            count[ord(c)-ord('a')]-=1
        return all (x==0 for x in count)
