class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
    
class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def is_empty(self):
        return self.head is None
    
    def display(self):

        current = self.head

        while current is not None:
            print(current.data, end=" ->")
            current = current.next
        print("None")
    def push_front(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
    def push_back(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next is not None:
            current = current.next
        current.next = new_node
    def delete(self, value):
        if self.head is None:
            return
        
        if self.head.data == value:
            self.head = self.head.next
            return
        
        current = self.head 
        while current.next is not None:
            if current.next.data == value:
                current.next = current.next.next
                return
            current = current.next
    def search(self, value):
        current = self.head
        while current is not None:
            if current.data == value:
                return True
            current = current.next
        return False

scores = SinglyLinkedList()
scores.push_back(100)
scores.push_back(250)
scores.push_back(175)
scores.push_front(50)
scores.display()

scores.delete(100)
scores.display()

print(scores.search(250))
print(scores.search(1))