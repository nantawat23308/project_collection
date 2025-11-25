import sys 
if len(sys.argv) == 1:
    print("fuck")

elif len(sys.argv) == 3 and sys.argv[1] == "-n":
    n = int(sys.argv[2])
    for _ in range(n):
        print("fuck")
    
else:
    print("usage: 6-Jan-2022.py")
    
