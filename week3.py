data = open("junk.txt") # Default is open for reading
for line in data: # Processes file line by line
    print(line[0:-1]) # Print the line without its final \n char
data.close()# Do not need the file any more