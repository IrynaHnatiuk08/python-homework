class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.first = None

    def append(self, data):
        new_node = Node(data)

        if self.first is None:
            self.first = new_node
        else:
            current = self.first

            while current.next is not None:
                current = current.next

            current.next = new_node

    def pop(self):
        if self.first is None:
            return None

        if self.first.next is None:
            value = self.first.data
            self.first = None
            return value

        current = self.first

        while current.next.next is not None:
            current = current.next

        value = current.next.data
        current.next = None
        return value

    def prepend(self, data):
        new_node = Node(data)
        new_node.next = self.first
        self.first = new_node

    def pop_first(self):
        if self.first is None:
            return None

        value = self.first.data
        self.first = self.first.next
        return value

    def display(self):
        current = self.first

        while current is not None:
            print(current.data, end=" -> ")
            current = current.next

        print("None")


linked_list = LinkedList()

linked_list.append(10)
linked_list.append(20)
linked_list.pop_first()
linked_list.prepend(5)
linked_list.append(30)
linked_list.pop()
linked_list.append(40)

print("Linked List:", end=" ")
linked_list.display()
