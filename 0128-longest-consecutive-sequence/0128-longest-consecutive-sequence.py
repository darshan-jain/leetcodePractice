class Solution(object):
    def longestConsecutive(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        maxlen = 0
        nums = set(nums)
        for num in nums:
            curNum = num
            curLen = 1
            if curNum-1 not in nums:
                while curNum+1 in nums:
                    curNum+=1
                    curLen+=1
            maxlen = max(maxlen, curLen)
        return maxlen
        