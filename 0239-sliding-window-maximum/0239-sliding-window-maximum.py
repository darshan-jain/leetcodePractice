class Solution(object):
    def maxSlidingWindow(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """
        res = []
        maxheap = []
        for i in range(k):
            heapq.heappush(maxheap, (-nums[i],i))
        
        res.append(-maxheap[0][0])

        for i in range(k,len(nums)):
            while maxheap and maxheap[0][1]<=i-k:
                heapq.heappop(maxheap)
            heapq.heappush(maxheap, (-nums[i],i))
            res.append(-maxheap[0][0])
        return res

        