from Queue import Queue


def read_input() -> [int, list]:
    """
    a function that reads a text file formatted to the specifications and creates a list of lists of queues for each floor, as well as the capacity of the elevator

    Returns:
        list[list[Queue, Queue]]: the list of requests for each floor
        int: the capacity of the elevator
    """
    with open("input.txt", "r") as input: # reads in the input file
        lines = input.readlines()
        floors_cap = lines[1].strip().split(",")# splits line 2 into the number of floors and the capcaity
        floors = int(floors_cap[0])
        capacity = int(floors_cap[1])
        requests = []
        del lines[0:4] #get rid of the lines that preceed the requests
        for i in range (0, floors):
            #creating two queues for the requests from each floor
            up = Queue()
            down = Queue()
            


            try:
                line = lines[i].strip().split(":")
                line = line[1].strip().split(",")
                #adding the request to the appropriate queue
                for number in line:
                    if int(number) > i+1:
                        up.push(int(number))
                    else:
                        down.push( - int(number))
            except ValueError:
                pass
            requests.append([up, down])

        return capacity, requests


