class Solution(object):
    def lengthOfLongestSubstring(self, s):
        """
        :type s: str
        :rtype: int
        """
        hm = {}
        ans = 0 
        j=-1
        for i in range(len(s)):
            j = max(j, hm.get(s[i],-1))
            ans = max(ans, i-j)
            hm[s[i]]=i
        return ans
        