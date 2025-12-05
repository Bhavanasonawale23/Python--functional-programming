# 21 Aug
''' 1] Positional arguments => In a postional arguments values are passed to the function in the same order 
       as the parameter are defined, 
       if the order changes the result also changes
    
    2] Keyword arguments:In a keyword arguments we pass values by mentioning parameter name ,
       so in a keyword argument there is no need to maintain position as per function definition
'''

# def details(nm,ag,ct):
#     print(f'my name is {nm} i am {ag} years old i am from {ct}')

# details("Bhavana",21)


'''
3] Default argument =>
Default argument is parameter that  has a predefined value in definition
- if no value  is provided for it during function call the default value is used automatically
- if value is passed that value overides the default
'''

# def details(nm,course,inst="The Kiran academy"):
#     print(f'''
#             Name: {nm}
#             course: {course}
#             Institute name: {inst}
#         ''')

# details("Bhavana","Python")
# details("Bhavana","Python",'Java By kiran')

# def sum(n1,n2=9):
#     result=n1+n2
#     return result
# print(sum(5,6))

'''
4] Arbitary argument =>
    i] Positional Arbitary argument =>
        In Positional Arbitary argument we can accept multiple postional/ no.
        arguments and these arguments are stored as a tuple

    ii] Keyword Arbitary argument =>
        Keyword Arbitary argument we can accept multiple arguments and these arguments are stord in dictionary
'''

# def sum(*args):
#     print(args) # tuple =>(1, 2, 3, 4)

# sum(1,2,3,4)

# def sum(**kargs):
#     print(kargs) # dictionary =>{'name': 'Bhavana', 'age': 23, 'city': 'karad'}

# sum(name='Bhavana',age=23,city='karad')

# def mul(*args):
#     m=1
#     for num in args:
#         m=m*num
#     print(m)
# mul(10,5,2)


# def mul(**kargs):
#     m=1
#     for num in kargs.values():
#         m=m*num
#     print(m)

# mul(m1=10,m2=5,m3=2)

# create a function to check no. is prime or not
# def isprime(num):
#     for i in range(2,num):
#         if num%i==0:
#             print(False)
#             break
#     else:
#         print(True)
# isprime(5)


# 22 Aug

# create a function to check  one number is divisible by another or not

# def div(n1,n2):
#     if n1%n2==0:
#         print(True)
#     else:
#         print(False)
# div(10,2)

# x=10
# y=5
# def fun():
#     a=100
#     b=50
#     print('local scope/space data',a,b) # we can access local scope variable within local scope
#     print('global scope data ',x,y) # we can access global scope variable withi  local scope

# fun()

# x=10
# y=5
# def fun():
#     a=100
#     b=50
#     x=18
#     print('value of x is(global scope)',x)
# fun()

# x=10
# y=5
# def fun():
#     a=100
#     b=50
#     global x
#     x=17
#     print('value of x is(global scope)',x)# we can modify local scope variable within local scope => it will create local variable
# fun()

# ticket=10
# def booking(no_of_tickets):
#     global ticket

#     if ticket>no_of_tickets:
#         ticket=ticket-no_of_tickets
#         print('Done....')
#     else:
#         print('Not Available...')
# booking(6)

# Return=>It is statement/keyword in python,used return or send result/value back to the caller 

def sum(n1,n2):
    result=n1+n2
    return result
print(sum(5,6))


# print(sum(20,30))
# result=sum(90,30)
# print(result)

# def fun():
#     fname='Bhavana'
#     lname='Sonawale'
#     print('Hello...')
#     fullname=f'{fname} {lname}'
#     return fullname
#     print('Welcome')
# print(fun())

# def calci(n1,n2):
#     sum=n1+n2
#     sub=n1=n2
#     div=n1/n2
#     mul=n1*n2
#     return sum,sub,div,mul
# print(calci(10,5))
# sum,sub,div,mul=calci(10,20)
# print("sum is:",sum)

# create a function to check number is odd or not

# def isodd(num):
#     if num%2!=0:
#         return True
#     else:
#         return False
# print(isodd(4))

# # create a function to check number is negative or not
# def isnegative(num):
#     if num<0:
#         return True
#     else:
#         return False
# print(isnegative(-4))

#  create a function to reverse any string

# def reverse(word):
#     rev=''
#     for char in word:
#         rev=char+rev
#     return rev

# print(reverse('Bhavana'))

# create a function to count number of vowels in given string

# def vowels(string):
#     count=0
#     for char in string:
#         if char in 'aeiou':
#             count=count+1
#     return count
# print(vowels("Bhavana"))
    