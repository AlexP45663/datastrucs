import pandas as pd 
import matplotlib.pyplot as plt 



def compareFloors():
    #Generates a scatter graph comparing the effects of changing the number of floors 
    #Capacity is fixed to 10
    df_old = pd.read_csv("ResultsFloors.txt", sep="\s+", skiprows=1, header=None)
    df_old.columns = ["SCAN", "LOOK", "MYLIFT", "Capacity", "Floors", "Better"]
    df = df_old.dropna() #Cleaning data of any rows that are not formatted properly
    df = df.apply(pd.to_numeric, errors='coerce').astype('Int64') # Ensuring all entries are integers
    df = df.sort_values(by='Floors') 
    plt.clf() #Clearing graph to ensure no data points from previous plots
    #Plotting all algorithms number of floors
    plt.scatter(df["Floors"], df["SCAN"], label="SCAN")
    plt.scatter(df["Floors"], df["LOOK"], label="LOOK")
    plt.scatter(df["Floors"], df["MYLIFT"], label="MYLIFT")
    plt.xlabel("Floors")
    plt.ylabel("Travel Time")
    plt.title("Algorithm Performance for Floors")
    plt.legend()
    plt.savefig("x_PerfFloors.png")



def compareCapacity():
    #Generates a scatter graph comparing the effects of changing the capacity of the lifts
    #Floors are fixed to 20
    df_old = pd.read_csv("ResultsCapacity.txt", sep="\s+", skiprows=1, header=None)
    df_old.columns = ["SCAN", "LOOK", "MYLIFT", "Capacity", "Floors", "Better"] 
    df = df_old.dropna() #Cleaning data of any rows that are not formatted properly
    df = df.apply(pd.to_numeric, errors='coerce').astype('Int64') # Ensuring all entries are integers
    df = df.sort_values(by='Capacity')
    plt.clf() #Clearing graph to ensure no data points from previous plots
    #Plotting all algorithms capacity of the lifts
    plt.scatter(df["Capacity"], df["SCAN"], label="SCAN")
    plt.scatter(df["Capacity"], df["LOOK"], label="LOOK")
    plt.scatter(df["Capacity"], df["MYLIFT"], label="MYLIFT")
    plt.xlabel("Capacity")
    plt.ylabel("Travel Time")
    plt.title("Algorithm Performance for Capacity")
    plt.legend()
    plt.savefig("x_PerfCapacity.png")




def piechart(): 
    #Creates a pie chart showing how often each algorithm is more efficient than the other two 
    df_old = pd.read_csv("Results.txt", sep="\s+", skiprows=1, header=None)
    df_old.columns = ["SCAN", "LOOK", "MYLIFT", "Capacity", "Floors", "Better"]
    df = df_old.dropna() #Cleaning data of any rows that are not formatted properly
    plt.clf() #Clearing graph to ensure no data points from previous plots

    ss_count = (df.iloc[:, -1] == "MYLIFT").sum() #Counting instances where MYLIFT is the most efficient
    look_count = (df.iloc[:, -1] == "LOOK").sum() #Counting instances where LOOK is the most efficient
    scan_count = len(df) - (ss_count + look_count) #Determining instances where SCAN is the most efficient
    y = [ss_count, look_count, scan_count]
    myLabels = ["MYLIFT", "LOOK", "SCAN"]
    plt.title("Overall Algorithm Performance Comparison")
    #Plotting proportion of time with label of algorithm
    plt.pie(y, labels = myLabels)
    plt.savefig("x_Pass_proportions.png")



compareFloors()
compareCapacity()
piechart()

