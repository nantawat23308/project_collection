import re

url = "C:\\Users\\nantawats\\Desktop\\sequence_file_without_header.log"

# Read in the file
with open('file.txt', 'r') as file :
  filedata = file.read()

text = 'T3BXXXXXXXX'
# Replace the target string
filedata = filedata.replace('t3b', 'abcd')

# Write the file out again
with open('file.txt', 'w') as file:
  file.write(filedata)
match = re.search(r"^(.+), \.(.+)$",url)
a = re.search("^t3b.+", url)
print(a)
    