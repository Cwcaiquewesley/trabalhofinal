class Node:
    def __init__(self, data=None):
        self.data = data
        self.next = None

class Queue:
    def __init__(self):
        self.front = None
        self.rear = None
        self.size = 0

    def is_empty(self):
        return self.size == 0

    def enqueue(self, data):
        new_node = Node(data)
        if self.rear is None:
            self.front = self.rear = new_node
        else:
            self.rear.next = new_node
            self.rear = new_node
        self.size += 1

    def dequeue(self):
        if self.is_empty():
            return None
        temp = self.front
        self.front = temp.next
        if self.front is None:
            self.rear = None
        self.size -= 1
        return temp.data

class Stack:
    def __init__(self):
        self.head = None
        self.size = 0

    def is_empty(self):
        return self.size == 0

    def push(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
        self.size += 1

    def pop(self):
        if self.is_empty():
            return None
        popped = self.head.data
        self.head = self.head.next
        self.size -= 1
        return popped

class SinglyLinkedList:
    def __init__(self):
        self.head = None
        self.size = 0

    def append(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
        else:
            last = self.head
            while last.next:
                last = last.next
            last.next = new_node
        self.size += 1

    def to_list(self):
        elements = []
        current = self.head
        while current:
            elements.append(current.data)
            current = current.next
        return elements

def is_palindrome(sequence):
    stack = Stack()
    inverted_sequence = []
    for item in sequence:
        stack.push(item)
    while not stack.is_empty():
        inverted_sequence.append(stack.pop())
    return sequence == inverted_sequence

def bubble_sort_linked_list(sll):
    if sll.head is None:
        return
    end = None
    while end != sll.head:
        p = sll.head
        while p.next != end:
            q = p.next
            if p.data > q.data:
                p.data, q.data = q.data, p.data
            p = p.next
        end = p

def linear_search(sll, value):
    current = sll.head
    index = 0
    while current:
        if current.data > value:
            return current.data, index
        current = current.next
        index += 1
    return None, -1

def main():
    packets = [
        [1, 2, 3, 2, 1],
        [4, 5, 6, 7],
        [8, 9, 9, 8],
        [1, 1, 1, 1],
        [0, 1, 2, 3]
    ]

    input_queue = Queue()
    for packet in packets:
        input_queue.enqueue(packet)

    valid_identifiers_list = SinglyLinkedList()

    while not input_queue.is_empty():
        packet = input_queue.dequeue()
        if is_palindrome(packet):
            for identifier in packet:
                valid_identifiers_list.append(identifier)

    print("Lista Encadeada Bruta:", valid_identifiers_list.to_list())

    bubble_sort_linked_list(valid_identifiers_list)
    print("Lista Encadeada Final (ordenada):", valid_identifiers_list.to_list())

    search_value = 7
    found_value, index = linear_search(valid_identifiers_list, search_value)

    print(f"Resultado da Busca Linear por um valor maior que {search_value}:")
    if found_value is not None:
        print(f"O primeiro identificador maior que {search_value} é {found_value}, encontrado no índice {index}.")
    else:
        print(f"Nenhum identificador maior que {search_value} foi encontrado.")

if __name__ == "__main__":
    main()