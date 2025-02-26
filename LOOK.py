from Read_input_python import read_input
import heapq
from collections import deque
import sys
from SCAN import isEmpty
sys.setrecursionlimit(10000)

def requestsInDirection(floor: int, direction:str, requests:list) -> bool:
    found = False
    limit = 0
    if direction == "up":

        while((not found) and (floor < len(requests))):

            if len(requests[floor]) != 0:
                found = True     
                
            floor += 1
        
    else:
        while((not found) and (floor >= 0)):

            if len(requests[floor]) != 0:
                found = True     
                
            floor -= 1
        
    

    return found


def look(curr_floor: int, capacity: int,  direction: str, requests: list, liftQueue,floor_counter: int) -> None:
    
    x= 0
    print(f"Elevator is on floor: {curr_floor + 1}. the elevator currently has: {len(liftQueue)} passengers. this floor has {len(requests[curr_floor])} people wating")


    if ((isEmpty(requests)) and (len(liftQueue) == 0)): #base case: there are no remaining requests and no one is inside the elevator
        print("done")
        x= floor_counter
        f = open("Results.txt", "a")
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

        #check whether the elevator is empty
        elif len(liftQueue) == 0:
            #if it is, run requests in direction. if no more requests exist in the direction, change direction
            if (not requestsInDirection(next_floor, direction, requests)):
                next_floor = curr_floor
                if direction == "up":
                    direction = "down"
                else:
                    direction = "up"


    
        print(floor_counter)
        look(next_floor, capacity, direction, requests, liftQueue,floor_counter=floor_counter+1)
        
            
    
if __name__ == "__main__":
    elevator = []
    heapq.heapify(elevator)


    capacity, requests = read_input()
    (look(0, capacity, "up", requests, elevator, 0))
