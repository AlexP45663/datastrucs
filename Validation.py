def validateInput(filname: str = "Input.txt") -> bool:
    with open(filname) as f:
        lines = f.readlines()
        try:
            numfloors, capacity = lines[1].split(",")
            del lines[0:4]
            allfloors = []
            for line in lines:
                line = line.split(":")[0] + "," + line.split(":")[1]  
                line = line[0:len(line)-1]
                line = line.split(",")
                for x in line:
                    if x.strip(): 
                        allfloors.append(int(x))

                valid = True
                for x in allfloors:
                    if x > int(numfloors):
                        valid = False
                if(not valid):
                    raise RuntimeError("Your floor numbers exceed the number of floors")
                else:
                    return True
            
        except:
            raise RuntimeError("Your number of floors/capacity line is not formatted properly")
        
    
validateInput()


