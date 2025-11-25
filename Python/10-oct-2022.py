import json
with open(r"C:\\Users\\nantawats\\Desktop\\Project\\nantawat\\Project\\test_type.json") as f:
    data = json.load(f) 
    
data['slot']['0'] = 'box0'

with open(r"C:\\Users\\nantawats\\Desktop\\Project\\nantawat\\Project\\test_type.json", 'w+') as f:
    json.dump(data, f, indent=4)


