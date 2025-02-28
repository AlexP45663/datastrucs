import pandas as pd 
import matplotlib.pyplot as plt 



def compare_floors():
    df_old = pd.read_csv("Floors_Results.txt", sep="\s+", skiprows=1, header=None)
    df_old.columns = ["SCAN", "LOOK", "SSTF", "Capacity", "Floors", "Better?"]
    df = df_old.dropna()
    df.sort_values(by=['Floors'])

    plt.clf()
    plt.scatter(df["Floors"], df["SCAN"], label="SCAN")
    plt.scatter(df["Floors"], df["LOOK"], label="LOOK")
    plt.scatter(df["Floors"], df["SSTF"], label="SSTF")

    plt.xlabel("Floors")
    plt.ylabel("Iterations")
    plt.title("Algorithm Performance for Floors")
    plt.legend()
    plt.savefig("PerfFloors.png")



def compare_capacity():
    df_old = pd.read_csv("Capacity_Results.txt", sep="\s+", skiprows=1, header=None)
    df_old.columns = ["SCAN", "LOOK", "SSTF", "Capacity", "Floors", "Better?"]
    df = df_old.dropna()
    df.sort_values(by='Capacity')

    plt.clf()
    plt.scatter(df["Capacity"], df["SCAN"], label="SCAN")
    plt.scatter(df["Capacity"], df["LOOK"], label="LOOK")
    plt.scatter(df["Capacity"], df["SSTF"], label="SSTF")

    plt.xlabel("Capacity")
    plt.ylabel("Iterations")
    plt.title("Algorithm Performance for Capacity")
    plt.legend()
    plt.savefig("PerfCapacity.png")

def compare_requests():
    df_old = pd.read_csv("Requests_Results.txt", sep="\s+", skiprows=1, header=None)
    df_old.columns = ["SCAN", "LOOK", "SSTF", "Capacity", "Floors", "Better?"]
    df = df_old.dropna()
    df.sort_values(by='Capacity')

    plt.clf()
    plt.scatter(df["Requests"], df["SCAN"], label="SCAN", marker="o")
    plt.scatter(df["Requests"], df["LOOK"], label="LOOK", marker="s")
    plt.scatter(df["Requests"], df["SSTF"], label="SSTF", marker="^")

    plt.xlabel("Requests")
    plt.ylabel("Iterations")
    plt.title("Algorithm Performance for Capacity")
    plt.legend()
    plt.savefig("PerfRequest.png")



def piechart(): 
    df_old = pd.read_csv("Results.txt", sep="\s+", skiprows=1, header=None)
    df_old.columns = ["SCAN", "LOOK", "SSTF", "Capacity", "Floors", "Better?"]
    df = df_old.dropna()
    plt.clf()

    pass_count = (df.iloc[:, -1] == "P").sum()
    fail_count = len(df) - pass_count
    y = [pass_count, fail_count]
    myLabels = ["SSTF", "Other"]
    plt.title("Overall Algorithm Performance Comparison")
    plt.pie(y, labels = myLabels)
    plt.savefig("Pass_proportions.png")


compare_floors()
compare_capacity()

