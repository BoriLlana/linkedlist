class Node:
    def __init__(self, data):
        self.data = data
        self.next = None  # Pointer to the next node
        # TODO: Add a 'prev' pointer for the doubly linked list


class LinkedList: # TODO: Change to "DoublyLinkedList"
    def __init__(self):
        self.head = None

    def insert_at_end(self, data):
        """Insert a new node with given data at the end of the list."""
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            # TODO: For DLL, also set prev to None
            return

        current = self.head
        while current.next:
            current = current.next
        current.next = new_node
        # TODO: For DLL, set new_node.prev to current

    def insert_at_beginning(self, data):
        """Insert a new node at the start of the list."""
        new_node = Node(data)
        new_node.next = self.head
        # TODO: For DLL, set prev pointers accordingly
        self.head = new_node

    def delete_value(self, data):
        """Delete the first node containing the given data."""
        current = self.head

        # If head node is the one to delete
        if current and current.data == data:
            self.head = current.next
            # TODO: Update prev pointer of the new head if applicable
            return

        prev = None
        while current and current.data != data:
            prev = current
            current = current.next

        if current:
            prev.next = current.next
            # TODO: Also update the prev pointer of current.next if applicable

    def display(self):
        """Print the list elements."""
        elements = []
        current = self.head
        while current:
            elements.append(str(current.data))
            current = current.next
        print(" -> ".join(elements)) #TODO: For DLL, update to " <-> ".
        # TODO: Add reverse display for doubly linked list (optional)


if __name__ == "__main__":
    # Example usage
    sll = LinkedList() # TODO: Change to DoublyLinkedList
    sll.insert_at_end(10)
    sll.insert_at_end(20)
    sll.insert_at_end(30)
    sll.insert_at_beginning(5)
    sll.display()  # Output: 5 -> 10 -> 20 -> 30

    sll.delete_value(20)
    sll.display()  # Output: 5 -> 10 -> 30