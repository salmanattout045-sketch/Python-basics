f = open("test","r")
print(f.name) # that gives you the name of the file
f.close() #after were done with a specific file we close because sometimes its easier to hack and can have leaks and errors
f= open("liverpool")
print(f.mode)
f.close() # the problem is that we can sometimes forget thats why its better to get used to context managers cause it automatically closes after we use as
#context manager:

#1.
with open("test") as f:
    content = f.readlines()   # it gives you a list of all lines
    print(content)

#2
with open("test",) as f:
    content = f.readline()   # gives you all lines without the list
    print(content,end="")


#3
with open("test",) as f:
    for line in f:
        print(line,end="")  # its good but sometimes you want more control from what your reading in a file

#4
with open("test") as f:
    content = f.read(100)
    print(content,end="")
with open("test") as f:
    content = f.read(100)   #here you can read first 100 letters but the problem is that it keeps printing the first 100 charachters
    print(content,end="")

size_to_read = 100

with open("test", "r") as f:
    content = f.read(size_to_read)
    while len(content) > 0:
        print(content, end="*")
        content = f.read(size_to_read)

#now lets write
#1
#with open("test2.txt","w") as f:
    #f.write("test")

#and thats how we can copy files
    with open("test") as rf:
        with open ("test_copy.txt","w") as wf:
            for line in rf:
                wf.write(line)

