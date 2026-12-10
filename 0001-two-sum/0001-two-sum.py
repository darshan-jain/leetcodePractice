class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        hm = {}
        for i,num in enumerate(nums):
            diff = target-num 
            if diff in hm:
                return [i,hm[diff]]
            hm[num]=i
        return [-1,-1]
        