x=[2,4,2,6,8,10]
print(x)
print(x[3])   #index positive  
print(x[-1])   #negative
print(x[0:4:2]) # s3 start stop skip slicing
print(x[1:5:3])
print(x[0:5:1])
print(x[-2])
x.append("python")
print(x)
x.extend([1,2,3])
print(x)
print(x.count(2))
x.remove(8)
print(x)
x.pop(3)
print(x)
print(x.index(10))

x.insert(0,"xyz")
print(x)


for i in [2,4,2,6,8,10]:
    print(i)