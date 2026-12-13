a=1
b=2
c= "harry"
d=65.75
e=55.71
print(a+b)
print(c)
print(d+e)
print(a*d)
A= "Manu"
print(A)
print(type(A),A,type(a),a,type(d),d)
x, y, z = 1, 2, 3 #multiple assignment of values to multiple variables
print(x)
print(y)
print(z) 
x=y=z= "orange" #multiple assignment of same value to multiple variables
print(x)
print(y)
print(z) 

fruits = ["apple", "banana", "cherry"]
x, y, z = fruits #unpacking a list into variables
print(x)
print(y)
print(z)

m="Manu"
def myfunc():
    print("Hello "+m)

myfunc()