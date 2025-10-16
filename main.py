file = open("amna.txt", "r")

line1 = file.readline()
print("First line:", line1)

lines = [file.readline() for _ in range(3)]
print("Next three lines:")
for l in lines:
    print(l, end="")

all_lines = file.readlines()
print("\nAll remaining lines:")
print(all_lines)

file.close()
file = open("example.txt", "r")
print("\nLoop through all lines:")
for line in file:
    print(line, end="")

file.close()
