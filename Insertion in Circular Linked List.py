#Implementation of Insertion in Circular Linked List in Python
# Node class
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

# Circular Linked List class
class CircularLinkedList:
    def __init__(self):
        self.head = None

    # Insert node at the end of the circular list
    def insert(self, data):
        new_node = Node(data)
        
        # If list is empty, point new node to itself
        if not self.head:
            self.head = new_node
            new_node.next = self.head
            return

        # Otherwise, traverse to the last node
        temp = self.head
        while temp.next != self.head:
            temp = temp.next

        # Insert new node at the end and link it to head
        temp.next = new_node
        new_node.next = self.head

    # Display all nodes in circular linked list
    def display(self):
        if not self.head:
            print("List is empty.")
            return

        temp = self.head
        while True:
            print(temp.data, end=" → ")
            temp = temp.next
            if temp == self.head:
                break
        print("(back to head)")

# Example usage
cll = CircularLinkedList()
cll.insert(10)
cll.insert(20)
cll.insert(30)
cll.display()
