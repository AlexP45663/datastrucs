
def sstf_elevator_system(requests, start_floor, capacity):
    current_floor = start_floor -1
    total_seek_time = 0
    seek_sequence = []
    elevator = []  
    dropOff = 0
    Up = True
    floor_requests = []
    for i in range(len(requests)):
        adjusted_requests = []
        for target in requests[i]:
            adjusted_floor = max(target - 1, 0)  
            adjusted_requests.append(adjusted_floor)
        floor_requests.append(adjusted_requests)
    #decremenmting the input values recieved by 1, 
    while floor_requests.count or elevator:
        if len(elevator) == capacity:# to prevent issues where the elevator will keep trying to pick people up when its full
            possible_stops = []
            for floor in elevator:  
                if floor not in possible_stops:
                    possible_stops.append(floor)
            dropOff = capacity + capacity
        elif dropOff > capacity: # the drop off counter is to prevent people being in the elevator for a long time, so it prioritises
            # drop offs after the max has been reached, this doesnt stop people from getting on however 
            possible_stops = []
            for floor in elevator:
                if floor not in possible_stops:
                    possible_stops.append(floor)
            dropOff = dropOff-1
        else:# when there is room for picking people up, it adds floors that the people in the elevator dont need to go to,
            
            dropOff = 0
            possible_stops = []
            for floor in elevator:  
                if floor not in possible_stops:
                    possible_stops.append(floor)
            for target in range(len(floor_requests)-1): 
                if target not in possible_stops:
                    possible_stops.append(target)

        if not possible_stops:
            break  
        
        # scan elements 
        if(Up == False and dropOff == 0):#Scan UP  Needs to drop off everyon  before it goes up or down, 
            #this is to prevent areas getting isolated while the elevator isnt full
            lower_floors = []
            for i in possible_stops:
                if i< current_floor:
                    lower_floors.append(i)
            if lower_floors:   
                closest_stop = min(lower_floors, key=lambda f: abs(current_floor - f))
            else:
               
                Up = True
                closest_stop = min(possible_stops, key=lambda f: abs(current_floor - f))  
 
        elif(Up == True and dropOff == 0): #Scan DOwn
            higher_floors =[]
            for i in possible_stops:
                if i> current_floor:
                    higher_floors.append(i)
            if higher_floors: 
                closest_stop = min(higher_floors, key=lambda f: abs(current_floor - f))
            else:
               
                Up = False 
                closest_stop = min(possible_stops, key=lambda f: abs(current_floor - f))  
        else: 
            closest_stop = min(possible_stops, key=lambda f: abs(current_floor - f))
        #closest_stop = min(possible_stops, key=lambda f: abs(current_floor - f))

        seek_sequence.append(closest_stop)
        total_seek_time += abs(current_floor - closest_stop)
        current_floor = closest_stop

        # Drop off passengers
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
            elevator =temp 
            print(f"Dropping off {len(departing_passengers)} passengers at floor {closest_stop + 1}")  # Convert back to 1-based for display

        # Pick up new passengers if there's space
        if len(elevator) < capacity and floor_requests[current_floor]:
            while len(elevator) < capacity and floor_requests[current_floor]:
                nearest_request = min(floor_requests[current_floor], key=lambda f: abs(current_floor - f))
                floor_requests[current_floor].remove(nearest_request)
                elevator.append(nearest_request)
            print(f"Picked up passengers at floor {current_floor + 1}")  # Convert back to 1-based

        # Display the current state
        printL = []
        for i in elevator:
            printL.append(i+1)
        print(f"Current floor: {current_floor + 1}, Elevator: {printL}")  # Convert back to 1-based for display
    printS = []
    for i in seek_sequence:
        printS.append(i+1)
    return  printS, total_seek_time  # Convert back to 1-based for the final result




start_floor = 1 # Start at floor 3 (1-based)
capacity = 3  # Maximum capacity of the elevator
import ReadforSSTFVerson,Read_input_python
requests = ReadforSSTFVerson.read_input()
capacity = Read_input_python.read_input()[0]

sequence, total_time = sstf_elevator_system(requests, start_floor, capacity)
print("\nSeek Sequence:", sequence)
print("Total Seek Time:", total_time)
