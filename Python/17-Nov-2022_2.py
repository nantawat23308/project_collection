import os
r = os.listdir()
urls = []
for i in r:
    url = r'C:\Users\nantawats\Desktop\New folder (3)\{}'.format(r)
    urls.append(url)
        
        

text = 'T3BXXXXXXX'


test = text[:2]
rep = text[3:-1]

for z in range(10):
    z = str(z)
    text.replace(rep,z)
# Read in the file

for listname in urls:
    with open(listname, 'r') as file :
        filedata = file.read()
        for line in filedata:
                filedata = filedata.replace(rep, rep)

# Replace the target strin

# Write the file out again
with open('file.txt', 'w') as file:
    file.write(filedata)