from Read_input_python import read_input
import heapq
from collections import deque
import sys
sys.setrecursionlimit(10000)



def isEmpty(pList: list) -> bool:
    """ 
    Checks whether all the queues inside of a list of queues have more than one value (meaning there are no more requests)

    Args:
        pList (list[deque]) : the list of queues

    Returns:
        bool: whether there are more requests
    
    """
    empty = True
    for floor in pList:
        if len(floor) > 0:
            empty = False
    return empty


def scan(curr_floor: int, capacity: int,  direction: str, requests: list, liftQueue, floors_traversed:int):
    

    print(f"Elevator is on floor: {curr_floor + 1}. the elevator currently has: {len(liftQueue)} passengers. this floor has {len(requests[curr_floor])} people wating")


    if ((isEmpty(requests)) and (len(liftQueue) == 0)): #base case: there are no remaining requests and no one is inside the elevator
        print("done")
        x= floors_traversed
        f = open("Results.txt", "w")
        f.writelines(f"{x},")
        f.close()    

    

    else:

        if direction == "up":
            step = 1
        else:
            step = -1

        #checks whether any passangers inside the lift need to get off at the current floor, and "lets them off" by dequiing them
        offcount = 0

        done = False
        while(not done):
    
            if len(liftQueue) != 0:

                nextfloor = abs(liftQueue[0])

                if nextfloor == curr_floor + 1:

                    heapq.heappop(liftQueue)
                    offcount += 1
                
                else:
                    done = True
            else:
                done = True
            
    
                
        #message to show how many people got off
        print(f"{offcount} passengers left the elevator. new capacity: {len(liftQueue)}")
        

        noRequests = False

        #"lets people on to the elevator" while the number of people inside is less than or equal to the capacity and while requests in the correct direction exist on the current floor
        oncount = 0
        while ((len(liftQueue) < capacity) and (not noRequests)):

            if len(requests[curr_floor]) == 0:
                noRequests = True

            else:

                if direction == "up":
                    
                    request = requests[curr_floor].pop()
                    #requests going down are negative in our queue, and since they are appened from the left, if request is negative that means that no more requests going up exist from the curent floor and we should not pick anyone else up
                    if request < 0:
                        requests[curr_floor].append(request)
                        noRequests = True
                    else:
                        heapq.heappush(liftQueue, request)
                        oncount += 1
                    


                else:
                    
                    request = requests[curr_floor].popleft() #since our down requests are inserted from the left

                    #requests going down are negative in our queue, and since they are appened from the left, if request is positive that means that no more requests going down exist from the curent floor and we should not pick anyone else up
                    if request > 0:
                        requests[curr_floor].appendleft(request)
                        noRequests = True
                    else:
                        heapq.heappush(liftQueue, request)
                        oncount += 1
                
        
        print(f"{oncount} passengers entered the elevator. new capacity: {len(liftQueue)}")


        next_floor = curr_floor + step
        nFloors = len(requests)

        #check whether the elevator is at the top or bottom floor. If it is, change the direction for the next call and change the next_floor to not be out of range
        if next_floor == -1:
            direction = "up"
            next_floor = 0
        elif next_floor == nFloors:
            direction = "down"
            next_floor = nFloors -1
    
        print(floors_traversed)
        scan(next_floor, capacity, direction, requests, liftQueue,floors_traversed=floors_traversed+1)
        
    
if __name__ == "__main__":
    elevator = []
    heapq.heapify(elevator)


    capacity, requests = read_input()
    scan(0, capacity, "up", requests, elevator,0)
