def sstf_system(requests,start_floor,capacity):
    current_floor = start_floor -1
    total_seek_time = 0
    seek_sequence = []
    elevator = []  #people in elevator 
    dropOff = 0
    Up = True
    #everything needs to be -1 as in the input 1 is the first floor
    #this makes use of arrays harder so we change this   
    floor_requests = {}
    for i in range(len(requests)):
        adjusted_requests = []
        for target in requests[i]:
            adjusted_floor = max(target - 1, 0)# prevents values less than 0
            adjusted_requests.append(adjusted_floor)
        floor_requests[i] = adjusted_requests
    # zero based 
   # while floor_requests.values()
    