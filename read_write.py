file = open('./python basics/text.txt')
#to read the contend of the file .
#(2)read that read bytes 
print(file.read(3))
# read line by line using readline method
print(file.readline())
print(file.readline())
print(file.readline())
file.close()