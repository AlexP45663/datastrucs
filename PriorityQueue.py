import numpy as np
class PriorityQueue:
    """
    An implementation of a priority queue using heaps implemented using arrays
    
    Attributes:
        max (int): the maximum number of elements the priority queue can hold, set by the user at initialization
        array (np.Array): a numpy array of a size max
        size (int): the number of elements in the priority queue
    """

    def __init__(self, maxSize):
        self.array : np.array = np.full(maxSize, None)
        self.size : int = 0
        self.max : int = maxSize
        
    
    def __getParentIndex(self, index: int) -> int:
        """
        Private method to find the index of the parent node given the index of it's child node

        Args: 
            index (int): the index of the child node
        
        Returns:
            int: the index of the parent node
        """
        return (index-1) // 2
    
    def __getLeftChildIndex(self, index: int) -> int:
        """
        Private method to find the index of the left child's node given the index of a parent node

        Args: 
            index (int): the index of the parent node
        
        Returns:
            int: the index of the left child node
        """
        return 2*index + 1
    
    def __getRightChildIndex(self, index: int) -> int:
        """
        Private method to find the index of the right child's node given the index of a parent node

        Args: 
            index (int): the index of the parent node
        
        Returns:
            int: the index of the right child node
        """
        return 2*index + 2
    
    def __swap(self, indexA: int, indexB: int) -> None:
        """
        Private method to swap two nodes
        raises an error if one of the nodes is empty

        Args: 
            indexA (int): the index of the first node
            indexB (int): the index of the second node
        """
        if ((indexA is None) or (indexB is None)):
            raise RuntimeError("trying to swap with an empty node")
        else:
            temp = self.array[indexA]
            self.array[indexA] = self.array[indexB]
            self.array[indexB] = temp
    
    def __heapify(self, i: int) -> None:
        """
        Private recursive method to re arange the heap after a pop so that each child node is smaller than it's parent node

        Args:
            i (int): the index of the parent node

        """
        
        #getting the indexes of the two children
        left_i = self.__getLeftChildIndex(i)
        right_i = self.__getRightChildIndex(i)
        
        #checking that the left index is not out of range for our heap. if it is bigger than or equal to size, it may be out of range of the array or the value stored at it is None
        if left_i < self.size:

            #same check on the right index, left is checked first as the right index is always bigger than the left and so if the left is bigger than or equal to size, so is the right one
            if right_i < self.size:

                #finding the smallest value out of the two children and storing it's index
                if self.array[right_i] < self.array[left_i]:
                    min = right_i
                else:
                    min = left_i
            
            else:
                #if a left child exists but a right does not, the left is the min
                min = left_i
            
            #if the minimum of the two children is lesser than the parent, they are swapped, the new i is set to the old min and the function calls itself again until no more swaps occur
            if self.array[min] < self.array[i]:
                self.__swap(min, i)
                i = min
                self.__heapify(i)

        
        

    def push(self, data: int) -> None:
        """
        A method to add a new node to the heap
        ensures it is placed in a correct place in the heap (it's parent node is smaller than it)
        throws an exception if the heap is full

        Args:
            data (int): the value to be entered into the heap
        """
        #check if the array is full
        if self.size == self.max:
            raise RuntimeError("trying to push to a full heap")
        else:
            #add the item to the end of the heap by using the size as the index, then increase the size by 1
            curr_i = self.size
            self.array[curr_i] = data
            self.size += 1
           



            done = False
          
            #loop until the parent of the current node is not larger than it
            while not done:
               
           
                #if the curr_i is 0 then it is at the root of the tree and therefore we are done 
                if(curr_i == 0):
                    done = True
                #if the element and the current index is smaller than the element at it's parent index, we swap the two elements
                elif (self.array[curr_i] < self.array[self.__getParentIndex(curr_i)]):
                    
        
                    self.__swap(curr_i, self.__getParentIndex(curr_i))
                    #then we set the current index to be the old parent index
                    curr_i = self.__getParentIndex(curr_i)
                else:
                    done = True
                
    def pop(self) -> int:
        """
        A method to get the smallest element (the root) in the heap and then remove it,
        rearanging the heap appropriately so that the new root is again the smallest value

        Returns:
            int: the smallest value in the heap
        """
        if self.array[0] is None:
            raise RuntimeError("trying to pop from an empty priority queue")
        
        # getting the value to return later
        data = self.array[0]
      
        #decreasing the size by one
        self.size -= 1
        
        
        #setting the root of the heap to be the last value in the heap
        self.array[0] = self.array[self.size]
        #setting the old location of the alue we just set as the root to None
        self.array[self.size] = None

        #running the heapify function to sort the heap appropriately
        self.__heapify(0)

        return data

    def peek(self) -> int: 
        """
        A method that returns the smallest value (root) in the heap without removing it

        Returns:
            int: the smallest value in the heap
        """
        if self.array[0] is not None:
            return self.array[0]
        else:
            raise RuntimeError("Trying to peek from an empty priority queue")
        
    def getSize(self) -> int:
        """
        A method that returns the number of elements inside the heap

        Returns:
            int: the number of elements in the heap
        """
        return self.size

