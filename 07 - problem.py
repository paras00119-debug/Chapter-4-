# check that the tuple type cannot br changed ?

a = (1,3,5,7,9,78,)
print(type(a))

a[2] = 10 # this will give an error because tuple is immutable and cannot be changed.