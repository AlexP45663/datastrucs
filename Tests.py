import pandas as pd 
import matplotlib.pyplot as plt 



def compareFloors():
    df_old = pd.read_csv("ResultsFloors.txt", sep="\s+", skiprows=1, header=None)
    df_old.columns = ["SCAN", "LOOK", "MYLIFT", "Capacity", "Floors", "Better?"]
    df = df_old.dropna()
    df = df.apply(pd.to_numeric, errors='coerce').astype('Int64')
    df = df.sort_values(by='Floors')
    plt.clf()
    plt.scatter(df["Floors"], df["SCAN"], label="SCAN")
    plt.scatter(df["Floors"], df["LOOK"], label="LOOK")
    plt.scatter(df["Floors"], df["MYLIFT"], label="MYLIFT")
    plt.xlabel("Floors")
    plt.ylabel("Iterations")
    plt.title("Algorithm Performance for Floors")
    plt.legend()
    plt.savefig("x_PerfFloors.png")



def compareCapacity():
    df_old = pd.read_csv("ResultsCapacity.txt", sep="\s+", skiprows=1, header=None)
    df_old.columns = ["SCAN", "LOOK", "MYLIFT", "Capacity", "Floors", "Better"]
    df = df_old.dropna()
    df = df.sort_values(by='Capacity')
    plt.clf()
    plt.scatter(df["Capacity"], df["SCAN"], label="SCAN")
    plt.scatter(df["Capacity"], df["LOOK"], label="LOOK")
    plt.scatter(df["Capacity"], df["MYLIFT"], label="MYLIFT")
    plt.xlabel("Capacity")
    plt.ylabel("Iterations")
    plt.title("Algorithm Performance for Capacity")
    plt.legend()
    plt.savefig("x_PerfCapacity.png")




def piechart(): 
    df_old = pd.read_csv("Results.txt", sep="\s+", skiprows=1, header=None)
    df_old.columns = ["SCAN", "LOOK", "MYLIFT", "Capacity", "Floors", "Better?"]
    df = df_old.dropna()
    plt.clf()

    ss_count = (df.iloc[:, -1] == "MYLIFT").sum()
    look_count = (df.iloc[:, -1] == "LOOK").sum()
    scan_count = len(df) - (ss_count + look_count)
    y = [ss_count, look_count, scan_count]
    myLabels = ["MYLIFT", "LOOK", "SCAN"]
    plt.title("Overall Algorithm Performance Comparison")
    plt.pie(y, labels = myLabels)
    plt.savefig("x_Pass_proportions.png")


#compareFloors()
#compareCapacity()
piechart()

