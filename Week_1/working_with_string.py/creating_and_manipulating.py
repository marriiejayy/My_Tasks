#Upper
name="Ada Balogun"
print(name.upper())

# lower
sentence = "Python is Amazing" 
print(sentence.lower()) 

# strip
text = "  Abuja       "
print(text.strip())

# replace(
message = "I love Java"
print(message.replace("Java", "Python"))

# swapcase
text = "hello ABEOKUTA"
print(text.swapcase())

# lstrip
text = "   Nigeria"
print(text.lstrip())

#rstrip
text = "Nigeria     "
print(text.rstrip())

text = "Nigeria  is  lovely    "
print(text.rstrip())

fruits = "mango orange banana"
print(fruits.split())

text = "one,two,three,four"
print(text.rsplit(",", 2))

lines = "Line 1\nLine 2\nLine 3"
print(lines.splitlines())  


text = "Python"
print(text.ljust(15, "*"))  

print("Lagos".isalpha())
print("Lagos123".isalpha())