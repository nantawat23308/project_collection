def main():
    yell("this", "is", "what")
    
    
    """
    def yell(phrase): print(phrase.upper())
    """
    
def yell(*words):
    upp = map(str.upper, words)
    print(*upp)

if __name__ == '__main__':
    main()