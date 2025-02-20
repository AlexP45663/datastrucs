from collections import deque

def sstf_elevator_system(requests, start_floor, capacity):
    # Adjust the start floor to be 0-based
    current_floor = start_floor - 1  
    total_seek_time = 0
    seek_sequence = []
    elevator = []  # Stores target floors of people inside

    # Convert requests into a dictionary with 0-based indexing
    floor_requests = {
        i: set([max(target - 1, 0) for target in requests[i]]) for i in range(len(requests))
    }

    while any(floor_requests.values()) or elevator:
        # If the elevator is full, prioritize drop-offs
        if len(elevator) == capacity:
            possible_stops = set(elevator)  # Only consider drop-off stops
        else:
            # Consider both drop-offs and new pick-ups
            possible_stops = set(elevator) | {floor for floor, targets in floor_requests.items() if targets}

        if not possible_stops:
            break  # Stop if no requests are left

        # Pick the closest floor (SSTF)
        closest_stop = min(possible_stops, key=lambda f: abs(current_floor - f))

        # Move the elevator to the closest stop
        seek_sequence.append(closest_stop)
        total_seek_time += abs(current_floor - closest_stop)
        current_floor = closest_stop

        # Drop off passengers
        if closest_stop in elevator:
            departing_passengers = [f for f in elevator if f == closest_stop]
            elevator = [f for f in elevator if f != closest_stop]
            print(f"Dropping off {len(departing_passengers)} passengers at floor {closest_stop + 1}")  # Convert back to 1-based for display

        # Pick up new passengers if there's space
        if len(elevator) < capacity and floor_requests[current_floor]:
            while len(elevator) < capacity and floor_requests[current_floor]:
                nearest_request = min(floor_requests[current_floor], key=lambda f: abs(current_floor - f))
                floor_requests[current_floor].remove(nearest_request)
                elevator.append(nearest_request)
            print(f"Picked up passengers at floor {current_floor + 1}")  # Convert back to 1-based

        # Display the current state
        print(f"Current floor: {current_floor + 1}, Elevator: {[f + 1 for f in elevator]}")  # Convert back to 1-based for display

    return [f + 1 for f in seek_sequence], total_seek_time  # Convert back to 1-based for the final result

# Example input (1-based floors)
requests = [
    [2, 4],  # Floor 1 (0-based: 0): People want to go to floors 2 and 4 (1-based)
    [5, 3],  # Floor 2 (0-based: 1): People want to go to floors 5 and 3 (1-based)
    [5],     # Floor 3 (0-based: 2): A person wants to go to floor 5 (1-based)
    [],      # Floor 4 (0-based: 3): No requests
    [1, 3],  # Floor 5 (0-based: 4): People want to go to floors 1 and 3 (1-based)
    []       # Floor 6 (0-based: 5): No requests
]

start_floor = 3  # Start at floor 3 (1-based)
capacity = 3  # Maximum capacity of the elevator

start_floor = 1 # Start at floor 3 (1-based)
capacity = 3  # Maximum capacity of the elevator
import ReadforSSTFVerson,Read_input_python
requests = ReadforSSTFVerson.read_input()
capacity = Read_input_python.read_input()[0]

sequence, total_time = sstf_elevator_system(requests, start_floor, capacity)
print("\nSeek Sequence:", sequence)
print("Total Seek Time:", total_time)
