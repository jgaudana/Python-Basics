# result=int(input("enter number"))
# print(type(result))

str1="hello"
list1=[]

for iteam in str1:
    list1.append(iteam)

print(list1)

list1=[letter for letter in str1]
list1=[num *2 for num in range(0,100,13) for num in(0,100,15) if(num%4)==0]

list2=[num*4 if num%2==0 else 1 for num in range(0,100,9)]
print(list2)

