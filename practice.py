#with open("practice.txt", "r+") as f:
 #   data = f.read() 
#new_data=data.replace("Java", "Python")
#print(new_data)
def check_line():
    word="learning"
    data=True
    line_n0=1
    with open("practice.txt","r") as f:
        while data:
            data=f.readline()
            if(word in data):
                print(line_n0)
                return
            line_n0+=1

    return -1

print(check_line())


