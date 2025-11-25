import json
from PIL import Image
import os
current_path = os.path.dirname(os.path.abspath(__file__))
i = 'bosshogg'
if i == 'bosshogg':
    with Image.open(current_path+"/Bosshogg.jpg") as im:
        im.show()
else:
    with Image.open(current_path+"/Flash.jpg") as im:
        im.show()


print(current_path)