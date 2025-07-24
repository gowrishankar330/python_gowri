#file_path = "/Users/gowrishankar/python_gowri/text.txt"
#try:
#    with open(file_path, "r") as file:
#        content = file.read()
#        print(content)
#except FileNotFoundError:
#    print("file doesnt exists")

import json
import csv
file_path = "/Users/gowrishankar/python_gowri/examples.py/input.csv"
try:
    with open(file_path, "r") as file:
       # content = json.load(file)
         content = csv.reader(file)
         for x in content:
             print("\n", x[0])
except FileNotFoundError:
    print("file doesnt exists")