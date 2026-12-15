# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def partition(self, head, x):
        """
        :type head: Optional[ListNode]
        :type x: int
        :rtype: Optional[ListNode]
        """
        l=ListNode(0)
        c1=l
        r=ListNode(0)
        c2=r
        temp=head
        while temp:
            if temp.val<x:
                c1.next=temp
                c1=c1.next
            else:
                c2.next=temp
                c2=c2.next
            temp=temp.next
            
        c2.next=None
        c1.next=r.next

        return l.next


        
