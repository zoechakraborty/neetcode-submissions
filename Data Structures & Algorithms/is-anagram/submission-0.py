class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dict1 = {}
        dict2 = {}
        for x in s:
           dict1[x]= dict1.get(x,0) + 1

        for x in t: 
            dict2[x]= dict2.get(x,0) + 1

        if dict1 == dict2:
            return True
        return False