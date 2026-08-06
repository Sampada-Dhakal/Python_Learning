# a1 = "Hello"
# print(a1[0])
# a2 = "World"
# a3 = '''Hello texas
# How are you'''
# print(a3)
# print(type(a3))

# # to access character from string
# print(a1[3])

# text = "hello       World"
# print(len(text))


# for i in text:
#     print(i)

# text = "Python is a programming language"
# print("Python" in text)
# print("Django" in text)
# print("Django" not in text)
# print("P" in text)
# print("Pyh" in text)

# x = "The best things about python is syntax"
# if ("right" in x):
#     print("yes")
# else:
#     print("no")

# text2 = "hello World"
# print(text2[0:8])
# print(text2[2:8])
# print(text2[:9])
# print(text2[1:])
# print(text2[0:7:2])
# print(text2[-9:-1])

col = "Texas"
rev= ""
for i in col:
    rev = i + rev
print(rev)


# # modify string
# # upper 
# The upper() methods returns the string into uppercase
# x= "pyhton"
# print(x.upper())

# # lower
# The lower() mothods returns the string to lowercase
# x = "PYTHON"
# print(x.lower())

# # strip()
# The strip() methods removes any ehite space fron the beginning or the end 
# x = " python "
# print(x.strip())

# split()
# The split() breaks a string into samller parts and return in list
#  Syntax
# x.split(seperator)
# # example
# x = "I love python"
# print(x.spilt())

# # example:
# x = "apple, mango, banana"
# print(x.split(","))


# replce() mothos
# example
# x = "python"
# print(x.replace("p","s"))
# print(x.replace("py","sy"))
# print(x.replace("python","django"))

# h = "Hello"
# w = "World"
# print(h + " " + w)

# name= "Hi my name is sampada"
# age=19
# print(f"{name} and my age is {age}")


print(f"the sum of 2 and 3 is {2+3}")

# a = "hello\n world"
# print(a)

# \t
# \b backspace

name=input("Enter your name: ")
count = 0

for i in name:
    if(i=="a" or i=="e" or i=="o" or i=="u"):
    # if i.lower() in "aeiou":
        count +=1
print("Number of vowel is :", count)
    