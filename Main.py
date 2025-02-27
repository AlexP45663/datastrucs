import LOOK,SCAN,sstf
import create_input_file
Scores = []

for i in range(20):
    
    f = open("Results.txt","w")
    pass
    f.close
    create_input_file.create_input_file()
    from subprocess import call
    call(["python", "SCAN.py"])
    call(["python", "LOOK.py"])
    call(["python", "sstf.py"])
   
    f = open("Results.txt", "r")
    str = f.readline()
    str = str.split("\n")
    str = str[0]
    list =str.split(",")
    f.close()    
    Scores.append(list)
F =0
P =0
X =0
f = open("Results.txt", "w")
f.write("SCAN    , LOOK    ,SSTF    \n")

for i in Scores:
    for j in i:
        f.write(f"{j}  ")
    try:
        if(i[0]<i[2]): 
            f.write("F")
            F=F+1
        elif(i[0]>=i[2]):
            if(i[1]>i[2]):  
                f.write("P")
                P=P+1
            else:
                f.write("X")
                X=X+1
        f.write(f"\n")
    except:
        f.write("?")
        f.write(f"\n")

    
f.close() 
print(f"F:{F}")
print(f"P:{P}")
print(f"X:{X}")
print(Scores)
