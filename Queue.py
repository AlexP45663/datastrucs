from Node import Node

class Queue:
    """
    An implementation of a queue based on doubly linked lists

    Attributes:
        size (int): the number of elements in the queue
        head (Node): the first element of the queue
        tail (Node): the last element of the queue
    """


    
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def push(self, data: int):
        """
        Adds a new entry to the back of the queue

        Args:
            data (int): the data to be added
        """
        # creating a new node with the imputted data
        node = Node(data)

        # if the queue is empty we set both head and tail to be the new node
        if self.tail is None:
            self.tail = node
            self.head = node
        else:
            # if it is not empty, we set the "next" attribute of the new node to be the former head of the queue, and the "last" attribute of the former head to the new node
            node.setNext(self.head)
            self.head.setLast(node)
            # making the tail of the queue the new node
            self.head = node
        self.size += 1

    def pop(self) -> int:
        """
        Removes the last element in the queue, and returns it's data

        Returns: 
            int: the data in the last element of the queue
        """


        # if the queue is empty we raise an error
        if self.head is None:
            raise RuntimeError("the queue is empty")
        
        else:
            
            # getting the data from the tail and setting the new tail to be the Node before the old tail
            data = self.tail.getData()
            self.tail = self.tail.getLast()


            # if we popped the last element, we shoud set the head to be none aswell
            if self.tail is None:
                self.head = None

            # otherwise we get rid of the pointer to the old tail in the new tail
            else:
                self.tail.setNext(None)

            self.size -= 1
            return data
        
    def getSize(self) -> int:
        """
        Returns the number of elements in the queue

        Returns: 
            int: the number of elements in the queue
        """
        return self.size
    
    def peek(self) -> int:
        """
        lets the user see the last element of the queue without removing it

        Returns: 
            int: the data in the last element of the queue
        """
        if self.head is None:
            raise RuntimeError("the queue is empty")
        else:
            return self.tail.getData()
        

