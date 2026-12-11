class Solution(object):
    def findDuplicate(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        slow = 0 
        fast = 0 
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                break
        
        
        head = 0 
        while True:
            head = nums[head]
            slow = nums[slow]
            if head == slow:
                return head
        return -1
        
        