# Read and Write to a file
with open("readme.md","r", encoding="UTF-8", errors="ignore" ) as file:
    print(file.read())
with open("readme.md","w", encoding="UTF-8", errors="ignore") as file:
    print(file.write("This is a modified text"))

# Errorhandling
fileName = input("What is the file name?: ")
try:
    with open(fileName,"r", encoding="UTF-8", errors="ignore" ) as file:
        print(file.read())
except FileNotFoundError:
    print("File not found")
except errors as e:
    print("Error: ",e)
