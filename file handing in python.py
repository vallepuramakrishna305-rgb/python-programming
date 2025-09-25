#writing data to a file
#ex
f = open ("data.txt","w")
f.write("hello,python\n")
f.close()

#write lines
f = open("data.txt","w")
f.writelines(["line1/n","line2/n","line3/n"])
f. close()    
#reading data from a  fille 
f=open("data.txt","r")
print(f.read())   #reads entire file 
print(f.read(5))  #reads first 5 character
f.close()


#readline() 
f=open("data.txt","r")
print(f.readlines())    #first line 
print(f.readlines())    #second line 
f.close 


#readlines() 
f= open("data.txt","r")
lines= f.readlines() 
print(lines) #['line 1\n','line 2\n','line 3\n']
f. close()

#random access file operations 
f= open("data.txt","r")         #reads 5 character
print("pointer at.",f.tell())   #show

#random access file operations
f = open("data.txt","r")
print(f.read(5)) 
print("pointer at:",f.tell())
f.seek(0)
print(f.read(5)) 
f.close()
