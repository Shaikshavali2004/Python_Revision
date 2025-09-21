a=100
print(type(a))
b=10.0
print(type(b))
c="Shaikshavali"
print(type(c))
d=10+20j
print(type(d))
e=True
print(type(e))
r=range(3)
print(type(r))
l1=[1,2,3,4]
print(type(l1))
t1=(1,2,3,4)
print(type(t1))
s1=set({})
print(type(s1))
d1={'name':'Ssv', 'id':590}
print(type(d1))
b1=bytes([1,2,3,4])
print(type(b1))
ba=bytearray([2,3,4,5])
print(type(ba))
fz=frozenset({1,2,3})
print(type(fz))
nt=None
print(type(nt))
def login():
    pass

s=login()
print(type(s))

# output:
# <class 'int'>
# <class 'float'>
# <class 'str'>
# <class 'complex'>
# <class 'bool'>
# <class 'range'>
# <class 'list'>
# <class 'tuple'>
# <class 'set'>
# <class 'dict'>
# <class 'bytes'>
# <class 'bytearray'>
# <class 'frozenset'>
# <class 'NoneType'>
# <class 'NoneType'>