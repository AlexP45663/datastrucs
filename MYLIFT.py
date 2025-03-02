
def custom_min(list,check):
    """ 
    
    Here this builds on the min python function with key = lambda 
    Its differences are that when it recieves a negative number, it will instead return a positive version -1 
    x = (-x)-1
    This is because the elevator function does movement first in the loop and then picks up passengers, so without this 
    the elevator would move from its starting position without picking up any passengers,
    Check is the variable representing the current value 
    """ 
    try:#so it doesn't go to the same floor
        list.remove(check)
    except:
        check = check
    try:
        closest = list[0]
    except:
        return check 
    if(check == -start_floor):# for the start floor 
        check = check*-1
        check = check-1
        return check
    for val in list:
         if abs (check- val) < abs (check - closest):
            closest= val
    return closest



def twoDarrayEmpty(list):
    """ 
    Function identifies if a 2d array is empty or not 
    """ 
    for i in list:
        if(len(i)>0):
            return False
    return True


def sstf_elevator_system(requests, start_floor, capacity):
    start_floor = start_floor *-1# so the first pass of the custom min function returns the right value
    current_floor= start_floor
    total_seek_time = 0
    seek_sequence = []
    elevator = []  
    dropOff = 0# for when capacity is reached and dropping of passengers has to be priority 
    #testing variables 
    Upcount =0
    DownCount = 0
    elsecount =0
    x1 = 0
    x2= 0
    x3 =0
    
    Up = True
    floor_requests = []
    for i in range(len(requests)):# converts all floors from 1 being the bottom floor to 0 being the bottom floor
        #decrement by 1 
        adjusted_requests = []
        for target in requests[i]:  
            adjusted_floor = max(target - 1, 0)  
            adjusted_requests.append(adjusted_floor)
        floor_requests.append(adjusted_requests)
    #decrementing the input values recieved by 1, 
    while twoDarrayEmpty(floor_requests) == False or elevator:
        if len(elevator) == capacity:# to prevent issues where the elevator will keep trying to pick people up when its full
            possible_stops = []
            x1= x1+1
            for floor in elevator:  
                if floor not in possible_stops:
                    possible_stops.append(floor)
            dropOff = capacity + capacity
        elif dropOff > capacity and capacity>0:# the drop off counter is to prevent people being in the elevator for a long time, so it prioritises
            # drop offs after the max has been reached, this doesnt stop people from getting on however 
            possible_stops = []
            x2 =x2+1
            for floor in elevator:
                if floor not in possible_stops:
                    possible_stops.append(floor)
            dropOff = dropOff-1
            if(len(elevator) ==0 ):
                dropOff = 0
                x3=x3+1
                possible_stops = []
                for floor in elevator:  
                    if floor not in possible_stops:
                        possible_stops.append(floor)
                for target in range(len(floor_requests)): 
                    if target not in possible_stops:
                        if(len(floor_requests[target])>0): # only non empty floors will be added
                            possible_stops.append(target)       
        else:# when there is room for picking people up, it adds floors that the people in the elevator dont need to go to,
            dropOff = 0
            x3=x3+1
            possible_stops = []
            for floor in elevator:  
                if floor not in possible_stops:
                    possible_stops.append(floor)
            for target in range(len(floor_requests)): 
                if target not in possible_stops:
                    if(len(floor_requests[target])>0): # only non empty floors will be added
                        possible_stops.append(target)
        
        if not possible_stops:
            break  
        #Here when choosing what floor to move to, it takes heavy influence from LOOK and SCAN 
        #only moving certian directions until conditions are met 
        
        if(Up == False and dropOff== 0):# The dropoff here 
            
            lower_floors = []
            for i in possible_stops:
                if i< current_floor:
                    lower_floors.append(i)# only floors bellow current
            if lower_floors:   
                DownCount = DownCount+1#testing 
                closest_stop = custom_min(lower_floors,current_floor)
            else:
               
                Up = True
                closest_stop = custom_min(possible_stops,current_floor)
 
        elif(Up == True and dropOff ==0 ): #Scan Up
            higher_floors =[]
            for i in possible_stops:
                if i> current_floor:
                    higher_floors.append(i)
            if higher_floors: 
                Upcount = Upcount+1
                closest_stop = custom_min(higher_floors,current_floor)
            else:
               
                Up = False 
                closest_stop = custom_min(possible_stops,current_floor)
        else: #won't be run in final implementation but was used for testing in previous iterations 
            elsecount= elsecount+1
            closest_stop = custom_min(possible_stops,current_floor)
        


        seek_sequence.append(closest_stop)
        if(current_floor>=0):
            total_seek_time += abs(current_floor - closest_stop)# adding the distance between elevators to the total distance 
        else:
            total_seek_time# first floor, so it wont move, 
        current_floor = closest_stop
 
        #Dropping passengers off
        if closest_stop in elevator:
            temp = []
            for f in elevator:
                if f == closest_stop:
                    temp.append(f)
            departing_passengers =temp 
            temp = []
            for f in elevator:
                if f != closest_stop:
                    temp.append(f)
            elevator =temp #dequeueing elevator 
            print(f"Dropping off {len(departing_passengers)} at floor {closest_stop + 1}")  # Convert back to 1-based for display

        #picks up passengers if theres space in elevator 
        if len(elevator) < capacity and floor_requests[current_floor]:
            while len(elevator) < capacity and floor_requests[current_floor]:# prioritises picking up pasengers that, have the same target
            #floor as others 
                try:
                    for i in elevator:
                        if i in floor_requests[current_floor]:
                            elevator.append(i)
                            floor_requests[current_floor].remove(i)

                except:
                    print()
                if len(elevator) < capacity and floor_requests[current_floor]:
                    nearest_request = custom_min(floor_requests[current_floor],current_floor)
                    floor_requests[current_floor].remove(nearest_request)
                    elevator.append(nearest_request)
                # adding people to the elevator 
            print(f"Picked up at {current_floor + 1}")  #convert back to input format base 1 

        #display people in the elevator 
        printL = []
        for i in elevator:
            printL.append(i+1)
        print(f"Current floor: {current_floor + 1}, Elevator: {printL}")  #convert back to input format base 1 
    printS = []
    for i in seek_sequence:
        printS.append(i+1)# Needs to convert back to the bottom floor being 1
    print(f"x1:{x1}")# testing
    print(f"x2:{x2}")
    print(f"x3:{x3}")
    print(f"Upcount:{Upcount}")
    print(f"Downcount:{DownCount}")
    print(f"Elsecount:{elsecount}")



    return  printS, total_seek_time 



if __name__ == "__main__":

    start_floor = 1 
    import ReadforMYLIFT,ReadInput
    requests = ReadforMYLIFT.readInput()
    capacity = ReadInput.readInput()[0]
    # code for writing to file 
    sequence, total_time = sstf_elevator_system(requests, start_floor, capacity)
    print("\nSeek Sequence:", sequence)
    print("Total Seek Time:", total_time)
    x= total_time
    f = open("Results.txt", "a")
    f.writelines(f"{x},{capacity},{len(requests)}\n")
    f.close()    
