class Node:
    def __init__(self, data=None):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def insert_at_end(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def print_list(self):
        current = self.head
        elements = []
        while current:
            elements.append(str(current.data))
            current = current.next
        print(" -> ".join(elements) if elements else "Список порожній")

    def reverse(self):
        prev = None
        current = self.head
        
        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
            
        self.head = prev

    def insertion_sort(self):
        if not self.head or not self.head.next:
            return

        sorted_list_head = None
        current = self.head

        while current:
            next_node = current.next
            
            if sorted_list_head is None or sorted_list_head.data >= current.data:
                current.next = sorted_list_head
                sorted_list_head = current
            else:
                search = sorted_list_head
                while search.next and search.next.data < current.data:
                    search = search.next
                
                current.next = search.next
                search.next = current

            current = next_node

        self.head = sorted_list_head

def merge_sorted_lists(list1, list2):
    dummy = Node()
    tail = dummy

    current1 = list1.head
    current2 = list2.head

    while current1 and current2:
        if current1.data <= current2.data:
            tail.next = current1
            current1 = current1.next
        else:
            tail.next = current2
            current2 = current2.next
        tail = tail.next

    if current1:
        tail.next = current1
    elif current2:
        tail.next = current2

    merged_list = LinkedList()
    merged_list.head = dummy.next
    return merged_list

if __name__ == "__main__":
    print("--- Тестування реверсу та сортування ---")
    llist = LinkedList()
    llist.insert_at_end(4)
    llist.insert_at_end(1)
    llist.insert_at_end(3)
    llist.insert_at_end(2)

    print("Початковий список:")
    llist.print_list()

    print("\nРеверс списку:")
    llist.reverse()
    llist.print_list()

    print("\nСортування списку вставками:")
    llist.insertion_sort()
    llist.print_list()

    print("\n--- Тестування об'єднання двох сортованих списків ---")
    list_a = LinkedList()
    list_a.insert_at_end(1)
    list_a.insert_at_end(5)
    list_a.insert_at_end(9)

    list_b = LinkedList()
    list_b.insert_at_end(2)
    list_b.insert_at_end(3)
    list_b.insert_at_end(8)

    print("Список A:")
    list_a.print_list()
    print("Список B:")
    list_b.print_list()

    print("\nРезультат об'єднання:")
    merged = merge_sorted_lists(list_a, list_b)
    merged.print_list()