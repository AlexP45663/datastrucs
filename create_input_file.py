import random

def create_input_file(): 
    #Generating a random number of floors and capacity
    floors = random.randint(2, 100) 
    capacity = random.randint(4, 20) 
    #Creating a new file 
    with open("input.txt", "w") as file:
        file.write("# Number of Floors, Capacity\n")
        file.write(f"{floors}, {capacity}\n")
        file.write("\n# Floor Requests\n")
        
        for i in range(1,floors+1):
            #Creates a list of floor requests of a random length
            requests = []
            no_requests = random.randint(0, 20) 
            
            for j in range(no_requests):
                floor = random.randint(1, floors)
                #Excluding requests to remain at the same floor
                while floor == (i + 1): 
                    floor = random.randint(1, floors)
                requests.append(floor)
            #Writng the floors and all requests to the text file
            line = f"{i + 1}:" + ",".join(map(str, requests)) + "\n"
            file.write(line)

create_input_file()

  

