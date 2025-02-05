
#Scan
while True:
    up = True
    CurrentFloor =0
    stopped = True
    queue = []
    top = 5
    while queue.count is not 0:
        #####
        
        if(CurrentFloor == 0):
            up = True
        elif(CurrentFloor == top):
            up = False
        ### queuue stuff



        if(up == True):
            floor = floor+ 1
        elif(up == False):
            floor = floor+1            