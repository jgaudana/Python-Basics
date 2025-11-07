fruits = ["apple", "banana", "cherry"]
##for fruit in fruits:
##    print(fruit)


##for index, fruit in enumerate(fruits):
##    print(index, fruit)

d1={'k1':'a','k2':'b'}
##for i in d1.values():
##    print(i)

word='abcde'

##for i in word:
##    print(i)


list1=[6,1,2]

##for i in range(2,10,2):
##    print(i)
##print(list1)


##for i,j in enumerate(list1):
##    print( i,j)

list2=['a','b','c']
list3=list(zip(list1,list2))
####print(list3)
##print(list(list3))
##for item1, item2 in list3:
##    print(item1,item2)
##
##print(list(list3))
##for item1, item2 in list3:
##    print(item1,item2)

print('x' in list1)
print('a' in list2)
print(2 in list1)
print ('f' in word )
print ('a' in word )
print('k3' in d1.keys())
print('k3' in d1.values())
print('k3' in d1.items())
print('k1' in d1.keys())
print('k1' in d1.values())
print('k1' in d1.items())
print(('k1',1)in d1.items())
print(('k1','a')in d1.items())
