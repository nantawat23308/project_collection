import tkinter as tk
import json

def reg():
    x = input("Enter:")
    x.split('.')
    first = x[0]
    second = x[1]
    Data_col1 = [first]
    Data_col2 = [second]
    with open('play.json', 'w+') as f:
        json.dumps(Data_col1)
        json.dumps(Data_col2)
def output():
    try:
        x = input("hello what do you want:")
        y = input("hello what do you want to plus :")
        z = int(x) + int(y)
        print(z)
    except ValueError:
        print("fuck")
        
        
if __name__ == "__main__":
    output()
    reg()