import sys, re

regex = sys.argv[1]

for i in sys.stdin:
    if re.search(regex, i):
        sys.stdout.write(i)