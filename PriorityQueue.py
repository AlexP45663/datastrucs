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
                    parent_i = self.__getParentIndex(curr_i)
                    self.__swap(curr_i, parent_i)
                    #then we set the current index to be the old parent index
                    curr_i = parent_i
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

        done = False
        curr_i = 0
        while not done:
            
            # getting the indexes of the left and right children of the parent at curr_i
            left_i = self.__getLeftChildIndex(curr_i)
            right_i = self.__getRightChildIndex(curr_i)

            # if a left child exists and it's data is smaller than the parent's, we swap them and set the curr_i to the old left_i
            if ((self.array[left_i] is not None) and (self.array[left_i] < self.array[curr_i])):
                self.__swap(curr_i, left_i)
                curr_i = left_i
            # if a left child doesnt exist and a right child exists and it's data is smaller than the parent's, we swap them and set the curr_i to the old right_i
            elif((self.array[right_i] is not None) and (self.array[right_i] < self.array[curr_i])):
                self.__swap(curr_i, right_i)
                curr_i = right_i
            # if for the parent at curr_i no child exists with a value lower than the parent's value, we are done
            else:
                done = True
        return data

    def peek(self) -> int: 
        """
        A method to see the smallest value (root) in the heap without removing it

        Returns:
            int: the smallest value in the heap
        """
        if self.array[0] is not None:
            return self.array[0]
        else:
            raise RuntimeError("Trying to peek from an empty priority queue")
        
    def size(self) -> int:
        """
        A method that returns the number of elements inside the heap

        Returns:
            int: the number of elements in the heap
        """
        return self.size

