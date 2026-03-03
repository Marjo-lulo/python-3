import os

file = "m1/ma.txt"
if os.path.exists(file):
    print(f"The location '{file}' exists")
    if os.path.isfile(file):
        print("That is a file")
    elif os.path.isdir(file):
        print("That is a directory")
else:
    print(f"The location  doesn't exist")