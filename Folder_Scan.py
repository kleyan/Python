import os

path = input("Please input the path to the folder you want to scan: ")

folder = os.listdir(path)
file_count = len(folder)

#print(folder)
print(file_count)


