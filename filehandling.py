# Write data to file
f = open("demo.txt", "w")
f.write("Hello, this is file handling in Python")
f.close()
# Read data from file
f = open("demo.txt", "r")
data = f.read()
print(data)
f.close()
# Add data without deleting old content
f = open("demo.txt", "a")
f.write("\nThis is new line added")
f.close()
#Read File Line by Line
f = open("demo.txt", "r")

for line in f:
    print(line)

f.close()
S
