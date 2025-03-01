import LOOK,SCAN,sstf
import create_input_file
Scores = []

for i in range(50):
    
    f = open("Results.txt","w")
    pass
    f.close
    create_input_file.create_input_file()
    from subprocess import call
    call(["python", "SCAN.py"])
    call(["python", "LOOK.py"])
    call(["python", "sstf.py"])
   
    f = open("Results.txt", "r")
    str = f.readline().strip()
    vals = str.split(",")
    f.close()    
    Scores.append(vals)
F =0
P =0
X =0
f = open("Results.txt", "w")
f.write("SCAN    , LOOK    ,SSTF, Capacity, Floors, BEST   \n")

for i in Scores:
    for j in i:
        f.write(f"{j}  ")
    try:
        if((i[0]<i[1]) and (i[0]<i[2])): 
            f.write("SCAN")
            F+=1
        elif(i[1]<i[0]) and (i[1]<i[2]): 
            f.write("LOOK")
            F+=1
        else:
            f.write("SSTF")
            P+=1
        f.write(f"\n")
    except:
        f.write("?")
        f.write(f"\n")

    
f.close() 
print(f"F:{F}")
print(f"P:{P}")
print(f"X:{X}")
print(Scores)
