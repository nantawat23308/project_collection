import os

stream = os.popen('echo hello world dm.txt' )
output = stream.readlines()
output
