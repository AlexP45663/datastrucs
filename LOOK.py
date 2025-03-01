from Read_input_python import read_input
from PriorityQueue import PriorityQueue
from SCAN import isEmpty

def requestsInDirection(floor: int, direction:str, requests:list) -> bool:
    """
    Checks if there are any requests left from a given floor in a given direction

    Args:
        floor (int): the floor that the check runs from
        direction (str): "up" or "down", the direction that the check runs in
        requests (list[list[Queue, Queue]]): the list of requests
    
    Returns:
        bool: whether requests exist in the given direction from the given floor
    """

    found = False
    if direction == "up":

        while((not found) and (floor < len(requests))):

            if ((requests[floor][0].getSize() + requests[floor][1].getSize() > 0)):
                found = True 
                break    
     
            floor += 1
        
    else:
        while((not found) and (floor >= 0)):

            if ((requests[floor][0].getSize() + requests[floor][1].getSize() > 0)):
                found = True   
                break  
                
            floor -= 1
        
    

    return found
            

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

        #checking if the elevator is empty
        if liftQueue.getSize() == 0:

            #if it is, we check if no more requests exist in the direction were going in
            if (not requestsInDirection(curr_floor, direction, requests)):


                #if they don't, we switch direction
                if direction == "up":
                    direction = "down"
                else:
                    direction = "up"

        # incrimenting floors traversed
        floors_traversed += 1


        
   
    
    print("floors traversed: " , floors_traversed)
    f = open("Results.txt", "a")
    f.writelines(f"{floors_traversed},         {capacity},        {len(requests)}\n")
    f.close() 
