a=10
b=12.2       
c=3+3j
print(type(a), type(b), type(c))

a=0        # now a is int
a=12.2     # here a is float
print(a)

a=2
print(float(a))    #no data loss means implicite

a=2.0              # data loss means explicite type conversion
print(int(a))


a=True
b=False
print(type(a), type(b))


print(True==1)     
print(False==1)

