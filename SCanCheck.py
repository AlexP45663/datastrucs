def custom_min(list,check):
    curr = list[0]
    for val in list:
         if abs (check- val) < abs (check - curr):
            curr = val
    return curr

def sstf_elevator_system(requests, start_floor, capacity):
    # Adjust the start floor to be 0-based
    current_floor = start_floor -1
    total_seek_time = 0
    seek_sequence = []
    elevator = []  # Stores target floors of people inside
    dropOff = 0
    Up = True
    # Convert requests into a dictionary with 0-based indexing (without set)
    floor_requests = {}
    for i in range(len(requests)):
        adjusted_requests = []
        for target in requests[i]:
            adjusted_floor = max(target - 1, 0)  # Convert to 0-based index
            #if adjusted_floor not in adjusted_requests:  # Avoid duplicates
            adjusted_requests.append(adjusted_floor)
        floor_requests[i] = adjusted_requests
    while any(floor_requests.values()) or elevator:
        # If the elevator is full, prioritize drop-offs
        if len(elevator) == capacity:
            possible_stops = []
            for floor in elevator:  # Only consider drop-off stops
                if floor not in possible_stops:
                    possible_stops.append(floor)
            dropOff = capacity + capacity
        elif dropOff > capacity: # the drop off counter is to prevent people being in the elevator for a long time, so it prioritises
            # drop offs after the max has been reached, this doesnt stop people from getting on however 
            possible_stops = []
            for floor in elevator:
                if floor not in possible_stops:
                    possible_stops.append(floor)
            dropOff -= 1
        else:
            # Consider both drop-offs and new pick-ups
            dropOff = 0
            possible_stops = []
            for floor in elevator:  # Add drop-off stops
                if floor not in possible_stops:
                    possible_stops.append(floor)
            for floor, targets in floor_requests.items():  # Add floors with requests
                if targets and floor not in possible_stops:
                    possible_stops.append(floor)

        if not possible_stops:
            break  # Stop if no requests are left


        # Filter to only floors above current floor (SCAN)
        
        if(Up == False and dropOff == 0):#Scan UP  Needs to drop off everyon  before it goes up or down, 
            #this is to prevent areas getting isolated while the elevator isnt full
            lower_floors = []
            for i in possible_stops:
                if i< current_floor:
                    lower_floors.append(i)
            if lower_floors:  # If there are valid options
                closest_stop = min(lower_floors, key=lambda f: abs(current_floor - f))
            else:
                # No lower floors, switch direction (or handle as needed)
                Up = True
                closest_stop = min(possible_stops, key=lambda f: abs(current_floor - f)) 
 
 
        elif(Up == True and dropOff == 0): #Scan DOwn
            higher_floors =[]
            for i in possible_stops:
                if i> current_floor:
                    higher_floors.append(i)
            if higher_floors:  # If there are valid options
                closest_stop = min(higher_floors, key=lambda f: abs(current_floor - f))

            else:
                # No higher floors, switch direction (or handle as needed)
                Up = False 
                closest_stop = min(possible_stops, key=lambda f: abs(current_floor - f))  
        else: 
            closest_stop = min(possible_stops, key=lambda f: abs(current_floor - f))
  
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

# Example input (1-based floors)
requests = [
    [2, 4],  # Floor 1 (0-based: 0): People want to go to floors 2 and 4 (1-based)
    [5, 3],  # Floor 2 (0-based: 1): People want to go to floors 5 and 3 (1-based)
    [5],     # Floor 3 (0-based: 2): A person wants to go to floor 5 (1-based)
    [],      # Floor 4 (0-based: 3): No requests
    [1, 3],  # Floor 5 (0-based: 4): People want to go to floors 1 and 3 (1-based)
    []       # Floor 6 (0-based: 5): No requests
]


start_floor = 1 # Start at floor 3 (1-based)
capacity = 3  # Maximum capacity of the elevator
import ReadforSSTFVerson,Read_input_python
requests = ReadforSSTFVerson.read_input()
capacity = Read_input_python.read_input()[0]
print()
sequence, total_time = sstf_elevator_system(requests, start_floor, capacity)
print("\nSeek Sequence:", sequence)
print("Total Seek Time:", total_time)
