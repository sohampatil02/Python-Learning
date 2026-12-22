'''
Here are the important ones:
1. Case conversion methods
Method	Use
upper()	Converts to uppercase
lower()	Converts to lowercase
capitalize()	Capitalizes the first character
title()	Capitalizes every word
swapcase()	Changes uppercase to lowercase and vice versa
casefold()	Converts to lowercase for caseless comparison

2. Searching methods
Method	Use
find()	Finds the position of a substring
index()	Finds position, gives error if absent
count()	Counts occurrences
startswith()	Checks starting characters
endswith()	Checks ending characters
rfind()	Finds the last occurrence
rindex()	Finds last position, gives error if absent

3. Checking methods
Method	Use
isalpha()	Checks whether all characters are letters
isdigit()	Checks whether all characters are digits
isalnum()	Checks letters and numbers
islower()	Checks lowercase
isupper()	Checks uppercase
istitle()	Checks title case
isspace()	Checks whitespace
isnumeric()	Checks numeric characters
isdecimal()	Checks decimal characters
isascii()	Checks ASCII characters
isidentifier()	Checks valid Python identifier

4. Removing and modifying methods
Method	Use
strip()	Removes spaces from both ends
lstrip()	Removes spaces from left
rstrip()	Removes spaces from right
replace()	Replaces a substring

5. Splitting and joining methods
Method	Use
split()	Splits string into a list
rsplit()	Splits from right
splitlines()	Splits at line boundaries
join()	Joins elements into a string
partition()	Splits into three parts
rpartition()	Partitions from right

6. Other useful methods
Method	Use
center()	Centers the string
ljust()	Aligns left
rjust()	Aligns right
zfill()	Adds zeros at the beginning
format()	Formats a string
format_map()	Formats using a dictionary
expandtabs()	Replaces tabs with spaces
maketrans()	Creates a translation table
translate()	Translates characters
'''
#eg
name = "Narayani" 
print(len(name)) #prints the length of the string
print(name.count("a")) #counts the number of occurrences of "a" in the string
print(name.find("y")) #finds the index of the first occurrence of "y"
print(name.index("n")) #finds the index of the first occurrence of "n"
print(name.startswith("N")) #checks if the string starts with "N"
print(name.endswith("i")) #checks if the string ends with "i"
print(name.isalpha()) #checks if all characters are alphabetic
print(name.isdigit()) #checks if all characters are digits
print(name.isalnum()) #checks if all characters are alphanumeric
print(name.capitalize()) #capitalizes the first character of the string
