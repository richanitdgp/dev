"""
6. Reverse a Linked List — ⬜ assigned
Topic / pattern: Linked lists, pointer manipulation
LeetCode equivalent: #206 Reverse Linked List

Given the head of a singly linked list, reverse it and return the new head.

python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def reverse_list(head: ListNode | None) -> ListNode | None:
    ...

# Helpers for testing
def from_list(values):
    head = None
    for v in reversed(values):
        head = ListNode(v, head)
    return head

def to_list(head):
    out = []
    while head:
        out.append(head.val)
        head = head.next
    return out

Examples

to_list(reverse_list(from_list([1, 2, 3, 4, 5])))  -> [5, 4, 3, 2, 1]
to_list(reverse_list(from_list([1, 2])))           -> [2, 1]
to_list(reverse_list(from_list([])))               -> []

Challenge: Do it iteratively with O(1) extra space. Bonus: also write a recursive version and state its space cost.
"""

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class LinkedList:
    def __init__(self):
        self.head = None

    def reverse_linked_list_iterative(self):
        prev = None
        curr_node = self.head
        while curr_node:
            nxt = curr_node.next
            curr_node.next = prev
            prev = curr_node
            curr_node = nxt

        self.head = prev
        print(f"Completed reversing linked list with new head: {self.head.val}")

    def reverse_linked_list_recursive(self, head):
        if head is None:
            return None

        newHead = head
        if head.next:
            newHead = self.reverse_linked_list_recursive(head.next)
            head.next.next = head

        head.next = None

        return newHead


    # Function to insert a new node at the beginning
    def insert_at_beginning(self, val):
        new_node = ListNode()
        new_node.val = val
        new_node.next = self.head
        self.head = new_node

        print(f"Inserted new node at beginning with value: {val}")
        return new_node

    # Function to insert new node at the end
    def insert_at_end(self, val):
        new_node = ListNode(val)

        if self.head is None:
            self.head = new_node
            print(f"Inserted new node at the end with value: {val}")
            return new_node

        curr_node = self.head
        while curr_node.next is not None:
            curr_node = curr_node.next

        curr_node.next = new_node
        print(f"Inserted new node at the end with value: {val}")
        return new_node

    def print_linked_list(self):
        if self.head is None:
            print("List is empty, nothing to print")

        curr_node = self.head
        print_string = ""
        print("*********** Linked list: ")
        while curr_node is not None:
            print_string += str(curr_node.val) + " --> "
            curr_node = curr_node.next

        print(print_string)
        print ("***********")

if __name__ == "__main__":
    linked_list = LinkedList()
    linked_list.insert_at_beginning(1)
    linked_list.insert_at_end(2)
    linked_list.insert_at_end(3)
    linked_list.insert_at_end(4)

    linked_list.print_linked_list()
    linked_list.reverse_linked_list_iterative()
    linked_list.print_linked_list()

    linked_list.print_linked_list()
    linked_list.head = linked_list.reverse_linked_list_recursive(linked_list.head)
    linked_list.print_linked_list()
