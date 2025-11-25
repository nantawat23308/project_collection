import argparse

parser = argparse.ArgumentParser(description= "raw like fucking")
parser.add_argument("-n", default=1, help="number of arguments to fuck", type=int)
args = parser.parse_args()

for _ in range(int(args.n)):
    print("fuck")
    