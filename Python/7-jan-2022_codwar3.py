def is_isogram(string):
    for _ in string:
        if string.count(_) >=2:
            return False
        else:
            return True
        
is_isogram("good")