# rows=5
# num=1
# for i in range(1,rows+1):
#     for j in range(i):
#         print("",num, end="")
#         num+=1
#     print()
    

alphabets = ["a","b","c","d","a","b","d","t","e"]
new=[]

# for i in alphabets:
#     if i in new:
#         pass
#     else:
#         new.append(i)

# print(new)


# name_dict = {"name":"Masimba",
#              "age":23}

# name_dict.update({"Phone":"1234567"})

# name_dict["Phone2"] = "56788454"

# print(name_dict)



para ='''I am Masimba. I am a B Tech Student in CT University. I like to play chess. I love Python Programming so much.'''

vawels=["a","e","i","o","u"]
dict={}


for i in vawels:
    count=0
    for j in para.lower():
        if j==i:
            count+=1
    dict[f"{i}"]=f"{count}"

print(dict)
    
# vowels = {'a':2}

# name,age,email,phone,salary,dept

while True:
    name = input("enter a name: ")
    try:
        test = int(name[0])
        print("Please Enter a valid name.")
    except:
        print("your name has been recorded")
        break

           

