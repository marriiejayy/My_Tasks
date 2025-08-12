# indexing
word = "python"
print(word[0])  # p
print(word[-1]) # n

#Slicing
word= "python"
print(word[0:4]) 
print(word[2:])  
print(word[:3]) 
print(word[::2]) 
print(word[::-1])
print(word[::3]) 

word= "technology"
print(word[::3])
print(word[::4])
print(word[0])
print(word[4])
print(word[-1])

word= "alpha and omega"
print(word[6])
print(word[7])
print(word[3:5])

# Concatenation
a = "Hello"
b = "World"
print(a + " " + b)

a = "Good"
b = "morning"
c = "Mariam"
print(a + " " + b + " " + c)

a = "Good"
b = "morning"
c = "Mariam"
d = "Adepeju"
print(a + " " + b + " " + c + " " + d)

# repitition
word= "Hi!"
print(word *3)

# String Searching & Checking 
# Membership
text = "Python programming"
print("python" in text)
print("Java" not in text)

# find() / rfind()
text = "Hello World"
print(text.find("o"))
print(text.rfind("o"))

text = "Hello World Oke-Ilewo"
print(text.find("o"))
print(text.rfind("o"))

#`index() / rindex()`
text = "Hello World"
print(text.index("World"))

text = "HelloWorld"
print(text.index("World"))

text = "HelloWorld"
print(text.index("ello"))

# startswith() / endswith()
file_name = "data.csv"
print(file_name.startswith("data"))
print(file_name.endswith(".csv"))
print()