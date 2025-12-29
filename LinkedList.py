class Node:
    def __init__(self,data):
        self.data = data
        self.next = None 


class LinkedList:
    def __init__(self):
        self.head = None
        self.next=None

    def append(self, value):
        if self.head==None:
            self.head = Node(value)
            return
        current_node = self.head
        while current_node.next != None:
            current_node = current_node.next
        current_node.next=Node(value)

        
    def print (self):
        current_node = self.head
        joined_values = []
        while current_node != None:
            joined_values.append(str(current_node.data))
            current_node = current_node.next
        print(f"[{','.join(joined_values)}]")   

    def insert(self, index, value): 
        insert_node=Node(value)
        if index == 0:
            insert_node.next = self.head
            self.head = insert_node
            return
        
        current_node = self.head
        i = 0
        while current_node != None and index != i - 1 !=0:
            current_node = current_node.next
            i = i + 1

            
        if current_node == None:
            raise IndexError(f"Index {index} out of range")
        insert_node.next = current_node.next
        current_node.next = insert_node

    def delete (self, index):
        if self.head == None:
            raise IndexError(f"Index {index} out of range")
        if index == 0:
            self.head = self.head.next
            return
        current_node = self.head
        i = 0
        while current_node != None and index != i - 1:
            current_node = current_node.next
            i = i + 1

        if current_node == None or current_node.next == None:
            raise IndexError(f"Index {index} out of range")
        
        current_node.next = current_node.next.next

    def reverse(self):
        head_element = self.head
        head_element.next.next = head_element
            


        while head_element != None:
            next_element = head_element.next
            tail_head = head_element
            head_element.next = None
            head_element = next_element
            if next_element != None:
                next_next_element = next_element.next
                next_element.next = tail_head
                head_element = next_next_element
                
            

          

if __name__ == "__main__":
    ll = LinkedList()
    ll.append(1)
    ll.append(2)
    ll.append(5)
    ll.print()
    ll.insert(0, 7)
    ll.print()
    ll.insert(2, 9)
    ll.print()
    ll.insert(5, 11)
    ll.print()
    ll.delete(0)
    ll.print()
    ll.delete(1)
    ll.print()
    

    