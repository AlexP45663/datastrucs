from Read_input_python import read_input
from PriorityQueue import PriorityQueue



def isEmpty(pList: list) -> bool:
    """ 
    Checks whether all the queues inside of a list of queues have more than one value (meaning there are no more requests)

    Args:
        pList (list[list[Queue, Queue]]) : the list of queues

    Returns:
        bool: whether there are more requests
    
    """
    empty = True
    for floor in pList:
        if ((floor[0].getSize() + floor[1].getSize()) > 0):
            empty = False
    return empty

    
if __name__ == "__main__":
    
    capacity, requests = read_input()
    liftQueue= PriorityQueue(capacity)
    nFloors = len(requests)
    curr_floor = 0
    floors_traversed = 0
    direction = "up"


 

    #keeps looping while requests exist and the lift queue isnt empty
    while not ((isEmpty(requests)) and (liftQueue.getSize() == 0)):

        print(f"Elevator is on floor: {curr_floor + 1}. the elevator currently has: {liftQueue.getSize()} passengers.")
        

        #checks whether any passangers inside the lift need to get off at the current floor, and "lets them off" by popping them from the liftQueue
        offcount = 0

        done = False
        while(not done):
    
            if liftQueue.getSize() != 0:

                nextfloor = abs(liftQueue.peek())

                if nextfloor == curr_floor + 1:

                    liftQueue.pop()
                    offcount += 1
                
                else:
                    done = True
            else:
                done = True
            
    
                
        #message to show how many people got off
        print(f"{offcount} passengers left the elevator. new capacity: {liftQueue.getSize()}")
        

       

        #"lets people on to the elevator" while the number of people inside is less than or equal to the capacity and while requests in the correct direction exist on the current floor
        oncount = 0
        noRequests = False
        while ((liftQueue.getSize() < capacity) and (not noRequests)):

            if ((direction == "up") and (requests[curr_floor][0].getSize() > 0)):
                
                request = requests[curr_floor][0].pop()
                liftQueue.push(request)
                oncount += 1
            
            elif ((direction == "down") and (requests[curr_floor][1].getSize() > 0)):
                
                request = requests[curr_floor][1].pop() 
                liftQueue.push(request)
                oncount += 1
            else:
                noRequests = True

            
        
        print(f"{oncount} passengers entered the elevator. new capacity: {liftQueue.getSize()}")

        # incrimenting the curr_floor by 1 or -1 depending on the direction, then checking whether we are at the top or botom and switching direction if we are
        if direction == "up":
            curr_floor += 1
            if curr_floor == nFloors:
                direction = "down"
                curr_floor = nFloors -1
        else:
            curr_floor -= 1
            if curr_floor == -1:
                direction = "up"
                curr_floor = 0

        # incrimenting floors traversed
        floors_traversed += 1


        
   
    
    print("floors traversed: " , floors_traversed)
    f = open("Results.txt", "a")
    f.writelines(f"{floors_traversed},         {capacity},        {len(requests)}\n")
    f.close()  
    

        