f=open("sample.txt","a+")
f.write("Appending a new line.\n")      
print(f.read())
f.close()