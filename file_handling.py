# file_handling.py

with open("file.txt", "w") as f:
    f.write("Hello")

with open("file.txt", "r") as f:
    print(f.read())