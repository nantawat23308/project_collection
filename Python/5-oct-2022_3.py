def some():
    s = 'dim'
    
    return s
def fix():
    import json
    with open(r"C:\\Users\\nantawats\\Desktop\\Project\\nantawat\\Project\\test_type.json") as f:
        data = json.load(f) 
        data = data['slot']['0']
    return data
print(type(some()))
print(type(fix()))
print(fix())