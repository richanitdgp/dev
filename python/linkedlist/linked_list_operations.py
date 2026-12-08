# Class for each List Node
class ListNode:
    def __init__(self, val = 0, next = None):
        self.val = val
        self.next = next

# Class representing Linked List
class LinkedList():
    def __init__(self):
        self.head = None

    # Function to insert a new node at the beginning
    def insert_at_beginning(self, val):
        new_node = ListNode(val)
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

    def delete_from_beginning(self):
        if self.head is None:
            print("List is empty, nothing to delete")
            return None

        delete_node = self.head
        self.head = self.head.next
        print(f"Deleted node from beginning with value: {delete_node.val}")
        return delete_node

    def delete_from_end(self):
        if self.head is None:
            print("List is empty, nothing to delete")
            return None

        prev_node = self.head
        current_node = self.head.next
        while current_node.next is not None:
            current_node = current_node.next
            prev_node = prev_node.next

        prev_node.next = None
        print (f"Deleted node from end with value: {current_node.val}")
        return current_node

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

    def get_linked_list_length(self):
        if self.head is None:
            return 0

        curr_node = self.head
        length = 0
        while curr_node is not None:
            curr_node = curr_node.next
            length += 1

        return length

    def create_new_linked_list(self, vals):
        self.head = None
        for val in vals:
            self.insert_at_end(val)

    def remove_at_index(self, index):
        if index < 0 or index > self.get_linked_list_length():
            raise Exception("Index out of range")

        current_index = 0
        curr_node = self.head
        while current_index < index:
            if current_index == index - 1:
                curr_node.next = curr_node.next.next
                print(f"Removed node at index: {index}")
                break

            curr_node = curr_node.next
            current_index += 1

    def insert_at_index(self, index, val):
        if index < 0 or index > self.get_linked_list_length():
            raise Exception("Index out of range")

        if index == 0:
            self.insert_at_beginning(val)
            return

        current_index = 0
        curr_node = self.head
        while current_index < index:
            if current_index == index - 1:
                new_node = ListNode(val, curr_node.next)
                curr_node.next = new_node
                print(f"Inserted new node with value: {val} at index: {index}")
                break

            curr_node = curr_node.next
            current_index += 1


    def insert_after_value(self, after_val, new_val):
        if self.head is None:
            raise Exception("Cannot insert after value since list is empty.")

        curr_node = self.head
        while curr_node is not None:
            if curr_node.val == after_val:
                new_node = ListNode(new_val, curr_node.next)
                curr_node.next = new_node
                print(f"Inserted value {new_val} after value {after_val}")
                return
            curr_node = curr_node.next

        print(f"Reached end of list but could not find the after value {after_val}")

    def remove_by_value(self, val):
        if self.head is None:
            raise Exception("List is empty, nothing to remove")

        curr_node = self.head
        while curr_node.next is not None:
            if curr_node.next.val == val:
                curr_node.next = curr_node.next.next
                print(f"Removed node with value: {val}")
                return
            curr_node = curr_node.next

        print(f"Reached end of list but could not find the value to remove {val}")


if __name__ == "__main__":
    linked_list = LinkedList()
    linked_list.insert_at_beginning(1)
    linked_list.insert_at_end(2)
    linked_list.insert_at_end(3)
    linked_list.insert_at_end(4)

    linked_list.print_linked_list()
    print(f"Linked list length: {linked_list.get_linked_list_length()}")

    linked_list.delete_from_end()
    linked_list.print_linked_list()
    print(f"Linked list length: {linked_list.get_linked_list_length()}")

    linked_list.delete_from_beginning()
    linked_list.print_linked_list()
    print(f"Linked list length: {linked_list.get_linked_list_length()}")

    linked_list.create_new_linked_list(["a", "b", "c", "d"])
    linked_list.print_linked_list()

    linked_list.remove_at_index(2)
    linked_list.print_linked_list()

    linked_list.remove_at_index(2)
    linked_list.print_linked_list()

    linked_list.insert_at_index(2, "d")
    linked_list.print_linked_list()

    linked_list.insert_at_index(2, "c")
    linked_list.print_linked_list()

    linked_list.insert_at_index(0, "A")
    linked_list.print_linked_list()

    linked_list.insert_after_value("A", "B")
    linked_list.print_linked_list()

    linked_list.insert_after_value("d", "e")
    linked_list.print_linked_list()

    linked_list.insert_after_value("p", "e")
    linked_list.print_linked_list()

    linked_list.remove_by_value("p")
    linked_list.print_linked_list()

    linked_list.remove_by_value("B")
    linked_list.print_linked_list()