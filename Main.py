import LOOK,SCAN,MYLIFT
import CreateInputFile
Scores = []
import Validation
for i in range(50):# number of times it repeats 
    
    f = open("Results.txt","w")
    pass#clearing the file
    f.close
    CreateInputFile.createInputFile()# new inputs
    if(Validation.validateInput()):   
        from subprocess import call# running each and every file
        call(["python", "SCAN.py"])
        call(["python", "LOOK.py"])
        call(["python", "MYLIFT.py"])
    
        f = open("Results.txt", "r")# writing results to file
        str = f.readline().strip()
        vals = str.split(",")#split by commas 
        f.close()    
        Scores.append(vals)#added to be written to file later 
F =0#used when mylift is worse than scan and look
P =0#used when mylift is better than scan and look
X =0#used when mylift is better than scan but not look 

f = open("Results.txt", "w")# writing complete results to file 
f.write("SCAN, LOOK, MYLIFT, Capacity, Floors, Best   \n")# columns 

for i in Scores:
    for j in i:
        f.write(f"{j}  ")# write scores
    try:
        print(i[0], i[1], i[2])
        if((i[0]<i[1]) and (i[0]<i[2])): 
            f.write("SCAN")# scan is better than mylift
            F+=1
        elif(i[1]<i[0]) and (i[1]<i[2]): 
            f.write("LOOK")# look is better than mylift
            F+=1
        else:
            f.write("MYLIFT")#mylift is best 
            P+=1
        f.write(f"\n")
    except:
        f.write("?")#elsen 
        f.write(f"\n")

    
f.close() 

