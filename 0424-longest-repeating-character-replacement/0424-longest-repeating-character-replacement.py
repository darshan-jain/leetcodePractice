class Solution(object):
    def characterReplacement(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        hm = {}
        l = 0 
        r = 0
        majority = 0  
        res = 0
        while r<len(s):
            hm[s[r]]=1+hm.get(s[r],0)
            majority = max(majority, hm[s[r]])
            while (r-l+1) > majority +k:
                hm[s[l]]-=1
                l+=1
            res = max(res, r-l+1)
            r+=1
        return res
            
        