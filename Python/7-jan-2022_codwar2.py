def disemvowel(string_):
    a = "aeiouAEIOU"
    for i in a:
        string_ = string_.replace(i,"") 
    return string_

def main():
    disemvowel("This website is for losers LOL!")
    
if __name__ == "__main__":
    main()