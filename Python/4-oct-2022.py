import os
import json
with open(os.path.join(os.path.dirname(__file__), 'test.json')) as test_type:
    file = json.loads(test_type.read())
    print(file)