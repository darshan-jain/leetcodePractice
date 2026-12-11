# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def mergeKLists(self, lists):
        """
        :type lists: List[Optional[ListNode]]
        :rtype: Optional[ListNode]
        """
        minheap = []
        dummy=ListNode(0)
        tail = dummy
        for i in range(len(lists)):
            if lists[i]:
                heapq.heappush(minheap, (lists[i].val,i,lists[i]))
        
        while minheap:
            v,r,node = heapq.heappop(minheap)
            tail.next = node
            tail = tail.next
            if node.next:
                heapq.heappush(minheap, (node.next.val, r,node.next))
        return dummy.next
        