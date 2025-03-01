import LOOK,SCAN,sstf
import create_input_file
Scores = []
import validation
for i in range(50):# number of times it repeats 
    
    f = open("Results.txt","w")
    pass#clearing the file
    f.close
    create_input_file.create_input_file()# new inputs
    if(validation.validateInput()):   
        from subprocess import call# running each and every file
        call(["python", "SCAN.py"])
        call(["python", "LOOK.py"])
        call(["python", "sstf.py"])
    
        f = open("Results.txt", "r")# writing results to file
        str = f.readline().strip()
        vals = str.split(",")#split by commas 
        f.close()    
        Scores.append(vals)#added to be written to file later 
F =0#used when sstf is worse than scan and look
P =0#used when sstf is better than scan and look
X =0#used when sstf is better than scan but not look 

f = open("Results.txt", "w")# writing complete results to file 
f.write("SCAN    , LOOK    ,SSTF, Capacity, Floors, BEST   \n")# columns 

for i in Scores:
    for j in i:
        f.write(f"{j}  ")# write scores
    try:
        if((i[0]<i[1]) and (i[0]<i[2])): 
            f.write("SCAN")# scan is better than sstf
            F+=1
        elif(i[1]<i[0]) and (i[1]<i[2]): 
            f.write("LOOK")# look is better than sstf
            F+=1
        else:
            f.write("SSTF")#sstf is best 
            P+=1
        f.write(f"\n")
    except:
        f.write("?")#elsen 
        f.write(f"\n")

    
f.close() 

