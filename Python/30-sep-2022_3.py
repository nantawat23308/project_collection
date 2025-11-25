import json
import os

file = open(os.path.join(r'C:\\Users\\nantawats\\Desktop\\Project\\nantawat\\Project\\test.json'))

file = file.read()
file = json.loads(file)

print(file["800-48554-03 07DP509973"]["PCBDL"]["AREACHECK"])

