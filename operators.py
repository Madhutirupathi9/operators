Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#arthematic
a=9
b=8
print(a+b)
17
print(a-b)
1
print(a*b)
72
print(a//b)
1
print(a/b)
1.125
print(a**b)
43046721
print(a%b)
1
#assignment
a=2
b=3
b+=a
b
5
b-=a
b
3
b*=a
b
6
b//=a
b
3
b/=a
b
1.5
b**=a
b
2.25
b%=a
b
0.25
0.25
0.25
#comparision
a=2
b=3
a<b
True
a>b
False
a<=b
True
a>=b
False
a!=b
True
a==b
False
#logical
a=5
b=4
a<b and b>a
False
a<=b and b>=a
False
a!=b and b==a
False
>>> a<b or b>a
False
>>> a<=b or b>=a
False
>>> a!=b or b==a
True
>>> not True
False
>>> not False
True
>>> #identify
>>> a=6
>>> if type(a) is int
SyntaxError: expected ':'
>>> if type(a) is int:
...     print("it is int")
... 
...     
it is int
>>> if type(a) is not int:
...     print("true")
... 
...     
>>> #membership
...     
>>> a=1,2,3,4,5,6,7,8
>>> if 8 in a:
...     print(8)
... 
...     
8
>>> if 9 in a:
...     print(9)
... 
...     
>>> if 9 not in a:
...     print(9)
... 
...     
9
