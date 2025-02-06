def read_input():
    with open("input.txt", "r") as input: # reads in the input file
        lines = input.readlines()
        floors_cap = lines[1].strip().split(",")# splits line 2 into the number of floors and the capcaity
        floors = int(floors_cap[0])
        capacity = int(floors_cap[1])
        requests = []
        del lines[0:4]
        for i in range (0, floors):
            requests.append([])
            floor = []
            try:
                line = lines[i].strip().split(":")
                line = line[1].strip().split(",")
                for number in line:
                   
            except ValueError:
                pass
            requests.append[]
        print(requests)



read_input()