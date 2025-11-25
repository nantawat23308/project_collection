def likes(names):
    # your code here
    
    people = []
    for name in names:
        people.append(name)
    
    i = len(people)
    if i ==0:
        return 'no one likes this'
    elif i ==1:
        first = people[0]
        return f'{first} like this'    
    
    elif i ==2:
        first,two = people[0], people[1]
        return f'{first} and {two} like this'
        
    elif i ==3:
        first,two,tree = people[0], people[1], people[2]
        return f'{first}, {two} and {tree} like this'
        
    else :
        first,two= people[0],people[1]
        num = str(len(people) - 2)
        return f'{first},{two} and {num} other like this'
    pass
