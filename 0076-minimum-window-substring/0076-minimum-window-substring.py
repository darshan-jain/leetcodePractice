class Solution(object):
    def minWindow(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: str
        """
        cnt = Counter(t)
        overall = len(cnt)
        l = 0 
        r = 0 
        res = "" 
        
        while r<len(s):
            if s[r] in cnt:
                cnt[s[r]]-=1
                if cnt[s[r]]==0:
                    overall-=1
                while overall==0:
                    if not res or len(res) > (r-l+1):
                        res = s[l:r+1]
                        
                    if s[l] in cnt:
                        cnt[s[l]]+=1
                        if cnt[s[l]]>0:
                            overall+=1
                    l+=1
            r+=1
        return res
                        
        