def main():
    n = int(input("What is n:"))

    for i in dog(n):
        print(i)
        
        
def dog(n):
    for i in range(n):
        yield "🐕"* i
        
if __name__ == "__main__":
    main()