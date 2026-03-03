tx = "I like pizza!"

file = "C:\\Users\\User\\OneDrive\\Desktopi\\output.txt"
try:
    with open(file,"a") as f:
        f.write("\n" + tx)
        print(f"txt file '{file}' was created")
except FileExistsError:
    print(f"That file already exists")