class Solution(object):
    def productExceptSelf(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]

        [1,2,3,4]
        [1,1,2,6]
        [24,12,4,1]

        """
        left = [1]
        for num in nums[:-1]:
            left.append(left[-1]*num)
        right = [1]
        for i in range(len(nums)-1,0,-1):
            right.append(right[-1]*nums[i])
        right = right[::-1]
        res = []
        for i in range(len(left)):
            res.append(left[i]*right[i])
        return res

        
        