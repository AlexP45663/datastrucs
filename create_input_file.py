import random

def create_input_file(): 
    floors = random.randint(1, 100) 
    capacity = random.randint(1, 100) 

    with open("input.txt", "w") as file:
        file.write("# Number of Floors, Capacity\n")
        file.write(f"{floors}, {capacity}\n")
        file.write("\n# Floor Requests\n")
        
        for i in range(floors):
            requests = []
            no_requests = random.randint(0, 20) 
            
            for j in range(no_requests):
                floor = random.randint(1, floors)
                while floor == (i + 1): 
                    floor = random.randint(1, floors)
                requests.append(floor)

            line = f"{i + 1}: " + ", ".join(map(str, requests)) + "\n"
            file.write(line)

create_input_file()

  

