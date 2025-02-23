def read_input():
    with open("input.txt", "r") as input: # reads in the input file
        lines = input.readlines()
        floors_cap = lines[1].strip().split(",")# splits line 2 into the number of floors and the capcaity
        floors = int(floors_cap[0])
        capacity = int(floors_cap[1])
        requests = []
        del lines[0:4]
        for i in range (0, floors):
            floor = []
            try:
                line = lines[i].strip().split(":")
               # print(line[1])
                line = line[1].strip().split(",")
               # print(line)
                for number in line:
                    floor.append(int(number))
                   
            except ValueError:
                pass
            requests.append(floor)
        print(requests)
        return requests



requests = read_input()
Currentfloor = 0
Up = True
for i in requests:
    if(Up == True):
    # temp
        i.sort()
print(requests)
