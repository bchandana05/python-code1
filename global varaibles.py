#global and local varaibles
#->a varaible inside and outside the function is called global
# and local varaibles
#a varaible define above the function and accessable to the
#entre gloabal spaceis called a gloabal varaible
#a varaible inside function is called loacl varaible


#global and local varaibles
#first case of global varaible
'''a=3
def check():
    print("inside value is",a)
check()
print("outside value is",a)'''
#second case of global varaible
'''a=2
def check1():
    a=5
    a=a**2
    print("inside value is", a)
check1()
print("outside value is",a)'''
#third case of global varaibles
'''a=4
b=3
def check2():
    a=7
    print("inside value is",a)
    a=10
    print("updated value is ",a+5)
    b=12
    b=b+a#local varaible
    print("value of is ",b)
check2()
print("a value is",a)
print("b value is",b)'''

#ususge of global keyword
#when user wants to access the global varaible inside the funtion directly and
#carry forward the updatede vale even outide the function
#the we need to use global keyword


#ususge of global keyword
'''a=5
def final():
    global a,b
    print("inside value is ",a)
    a=10
    print("updated value is",a)
    #global b
    b=15
    b=b+a
    print("value of b is ",b)
final()
print("a value is",a)
print("b value is",b)'''

#genrator
#no tuple comphrension in above cases if remove both cases and keep ()paraylses
#and the outconme is generator
    

#genrator
#a=[expr for var in collection/range]
'''a=[i for i in range (21)]
print(a)
print(type(a))

a=(i for i in range (16))
print(*a)
print(type(a))

a=(i for i in range(16))'''
#print(list(a))
#print(set(a))
#print(tuple(a))



#a genrator is also a fuction which can be used as an a iterrator(loop)by
#producinggroup of values where we use yeild keyword
#Yeild V/S return
#return will terminate the function whereas yeild can pass function and go on
#with evry succesive iteration

'''a,b=[int(x) for x in input("enter the value")
     .split(",")]
def check(a,b):
    while a<b:
        yeild a
        a=a+1
        yeild a
print(*check(a,b))

a,b=[int(x) for x in input("enter the values")
     .split(",")]
def check(a,b):
     while a<b:
         a=a+1
     return a
     #return a    
print(check(a,b))'''

#yeild V/S return

'''def mygen():
    #return "python"
    #return "java"
    #return "dsa"
    return "python" "java" "dsa"
print(*mygen())'''

'''def mygen():
    yield "vij"
    yield "hyd"
    yield "guj"
print(*mygen())'''

#next
'''d=mygen()
print(next(d))
print(next(d))
print(next(d))'''

#built-in functions

#fromkeys()
'''a="codegnan"

print(list(a))

print(tuple(a))
print(set(a))

#print(dict(a))

b=dict.fromkeys(a)
print(b)


b=dict.fromkeys(a,"chandana")
print(b)'''

#evaluate/ eval()
#evalute means it will accept any datatype
'''while True:
    a=int(input("a value"))
    b=int(input("b value"))
    print(a+b) 

while True:
    a=float(input("a value"))
    b=float(input("b value"))
    print(a+b) 

while True:
    a=input("a value")
    b=input("b value")
    print(a+b)
while True:
    a=eval(input("a value"))
    b=eval(input("b value"))
    print(a+b)
    print(type(a))'''

#zip()->we can combine multiple collection into one

'''a=[10,20,30,40,50]
students=["chandana","jyoshnavi","harika","bhavani","taruni"]

print(a+students)

b=zip(a,students)
print(b)

c=list(zip(a,students))
print(c)

d=set(zip(a,students))
print(d)

e=tuple(zip(a,students))
print(e)

f=dict(zip(a,students))
print(f)'''

#enumerate()-> we can give couter to the collection

'''students=["chandana","jyoshnavi","harika","bhavani","taruni"]
for i in range (len(students)):
    print(i,students[i])


b=dict(enumerate(students,100))
print(b)

b=list(enumerate(students,100))
print(b)

e=tuple(enumerate(students,100))
print(b)'''

#ASCII
print(chr(1))
#print(AtoZ)
#print(atoZ)
#ASCII for your name 

#task
'''for i in range(65,91):
    print(chr(i),)'''
'''name=input("enter a name")
for i in name:
    print(i,"-",ord(i))'''
#annonymus funtions(namesless functions)->we use a keyword called as lambda to
#create annonymus function
'''def f(x):
    print(2*x+5)
f(5)

def f():
    x=int(input("values"))
    print(2*x+5)
f() '''

#syntax
#a=lambda arg:expr

'''a=lambda x:(2*x+5)
print(a(5))'''


'''a=int(input("a value"))
b=lambda x:(2*x+5)
print(b(a)) '''

'''a=lambda x,y:x*y
print(a(2,4))

a=int(input("a value"))
b=int(input("b value"))
c=lambda a,b:a*b
print(c(a,b))'''

'''a="python"
b=lambda a:a.upper()
print(b(a))

b=lambda a:a.upper()
print(b("python"))


a=input("data")
b=lambda a:a.upper()
print(b(a))

name1=input("enter the name")
name2=input("enter the name")
c=lambda name1,name2:name1+name2.title()
print(c(name1,name2))

a,b=[x for x in input("enter the names").split(",")]
c=lambda a,b:(a+" "+b).title()
print(c(a,b))'''

#filter()
a=[1,2,3,4,5,6,7,8,9,11,20,30,40]
'''if a%2==0:
    print(a)#error

for i in a:
    if i%2==0:
    print(i,end=" ")

b=list(filter(lambda x:x%2==0,a))
print(b)
    
a=[[],()set(),{},None,3,4.5,"python",6+9j'''


#map()->each object in a collection forms a
#New collection
a=[10,5,8,9,20,100]
b=[3,6,12,25,30,98]
'''c=list(map(max,a,b))   
print(c)'''
c=list(map(min,a,b))   
print(c)



