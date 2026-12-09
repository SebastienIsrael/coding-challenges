
# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next



class Solution(object):
    def addTwoNumbers(self, l1, l2):
        """
        :type l1: Optional[ListNode]
        :type l2: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        current_l1 = l1
        current_l2 = l2
        new_array = []
        carry = None
        dummy = ListNode(0)
        current = dummy
        while current_l1 or current_l2:
            result = 0
            if current_l1:
                result += current_l1.val
                current_l1 = current_l1.next

            if current_l2:
                result += current_l2.val
                current_l2 = current_l2.next
            
            if carry:
                result += carry
                carry = None
            if result > 9:
                carry, result = result // 10, result % 10
                

            current.next = ListNode(result) 
            current = current.next
        if carry:
            current.next = ListNode(carry)

        return dummy.next



