Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#list[]
a=[2,5.9,"python",True,False]
a
[2, 5.9, 'python', True, False]
print(a)
[2, 5.9, 'python', True, False]
b=5.9
type(b)
<class 'float'>
b=[5.9]
type(b)
<class 'list'>
#append()
a=["python","java","c"]
a.append("ml")
a
['python', 'java', 'c', 'ml']
a.append("dsa","ai")
Traceback (most recent call last):
  File "<pyshell#12>", line 1, in <module>
    a.append("dsa","ai")
TypeError: list.append() takes exactly one argument (2 given)
a.append(["dsa","ai"]
a
         
SyntaxError: '(' was never closed
a.append(["dsa","ai"])
         
a
         
['python', 'java', 'c', 'ml', ['dsa', 'ai']]
#extend()
         
a=["apples","banana","grapes"]
         
a.insert(["kiwi","jackfruit"])
         
Traceback (most recent call last):
  File "<pyshell#19>", line 1, in <module>
    a.insert(["kiwi","jackfruit"])
TypeError: insert expected 2 arguments, got 1
a.extend(["kiwi","jackfruit"])
         
a
         
['apples', 'banana', 'grapes', 'kiwi', 'jackfruit']
#insert()
         
a=["pavani","nikhila"]
         
a.insert(0,"hasini")
         
a
         
['hasini', 'pavani', 'nikhila']
a=["pavani","nikhila","nagasri","vuneela"]
         
a.insert(0,"hasini")
         
a
         
['hasini', 'pavani', 'nikhila', 'nagasri', 'vuneela']
#index()
         
a=["black","red","green","blue"]
         
a.index("blue")
         
3
#copy()
         
a.copy()
         
['black', 'red', 'green', 'blue']
c=a.copy()
         
c
         
['black', 'red', 'green', 'blue']
#clear()
         
a.clear()
         
a
         
[]
b=[]
         
b.append("Arvind")
         
b
         
['Arvind']
b.append("Pavani")
         
b
         
['Arvind', 'Pavani']
#sort()
         
a=["c","ml","ai","ds","python"]
         
a.sort()
         
a
         
['ai', 'c', 'ds', 'ml', 'python']
b=[8,8,9,7,6,7,6,2,2,9]
         
b.sort()
         
b
         
[2, 2, 6, 6, 7, 7, 8, 8, 9, 9]
#reverse()
         
a=["Arvind","Kolli"]
         
a.reverse()
         
a
         
['Kolli', 'Arvind']
b=["pagolu","pavani"]
         
b.reverse()
         
b
         
['pavani', 'pagolu']
#pop()
         
a=["Arvind","Naidu","Kolli"]
         
a.pop()
         
'Kolli'
>>> a
...          
['Arvind', 'Naidu']
>>> a.pop("Naidu")
...          
Traceback (most recent call last):
  File "<pyshell#62>", line 1, in <module>
    a.pop("Naidu")
TypeError: 'str' object cannot be interpreted as an integer
>>> a.pop(1)
...          
'Naidu'
>>> a
...          
['Arvind']
>>> #remove()
...          
>>> a.remove("Arvind")
...          
>>> a
...          
[]
>>> #len()
...          
>>> a="Arvind"
...          
>>> len(a)
...          
6
>>> a=["Arvind"]
...          
>>> len(a)]
SyntaxError: unmatched ']'
>>> len(a)
1
>>> #count()
>>> a=["arvind","arvind","Kolli","naidu"]
>>> a.count("arvind")
2
>>> a.count("naidu")
1
