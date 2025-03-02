class Node:
    """
    A node with two pointers, next and last

    Attributes:
        data (int): the integer data stored in the node
        nextNode (Node): a pointer to the next node
        lastNode (Node): a pointer to the last node
    """
  

    def __init__(self, pData: int):
        self.data = pData
        self.nextNode = None
        self.lastNode = None
    
    def getData(self) -> int:
        """
        Method to return the data stored in the node

        Returns:
            int: the data stored in the node
        """
        return self.data
    
    def getNext(self):
        """
        A method to get the next node

        Returns:
            Node: the next node
        """
        return self.nextNode
    
    def getLast(self):
        """
        A method to get the last node

        Returns:
            Node: the last node
        """
        return self.lastNode

    def setNext(self, pNextNode):
        """
        A method to set the next node

        Args:
            pNextNode (Node): the node to be set as the nextNode
        """
        self.nextNode = pNextNode

    def setLast(self, pLastNode):
        """
        A method to set the last node

        Args:
            pLastNode (Node): the node to be set as the lastNode
        """
        self.lastNode = pLastNode

