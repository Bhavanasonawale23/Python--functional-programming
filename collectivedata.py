"""Data Types => - data type are classification that specify, which type of value a 
                   variable can hold
"""
#collective data type - collect multiple elements or data
 # e.g-list ,tuple,dictionary,set

# List => - list is comma seperated elements within square bracket[]
        # - it is ordered,mutable,heterogenous collection of elements where duplicates are allowed

'''Syntax:
        var=[e1,e2,e3,e4,....]

numbers=[10,20,30,40,50]
print(type(numbers))

students=['Bhavana','Snehs','Monali']
print(type(students))
 
#ordered:
l=[11,22,33,44,55] #sequence is not changed
print(l)

#unordered
s={23,45,11,22,67}
print(s)    #{33, 22, 55, 11, 44, 45}

#immutable :does not change  ,all the fundamental data types are immutable
# course='pythoon programming language'#object
c1=course.replace('oo','o')
print(course)
print(id(course))
print(id(c1))
print(c1)

num=199
print(num)
num=200
print(num)

#mutable: can make changes in data

num=[1,2,3,4] #object
print(id(num))
num.append(40)
print(num)
print(id(num))

#hetrogeneous

l= [10,20.90,'kunal',True,4+5j,'False',[1,2,3]]
print(l)

#duplicate values are present in list
l=[11,22,33,11,11,11]
print(l)

#duplicate values not allowed in dictionary
s={11,22,33,11,11,11,11}
print(s)

#     0        1       2                   3                4       5
l=['kunal','vivek','harish',['vaibhav','krushna','arun'],'pavan','jay']
                              #  0           1       2
print(l)
print(l[4])
print(l[2])
print(l[3][1])
print(l[3][2])
print(l[3][0][-3])


#slicing:

var[startIndex : EndIndex : StepValue]

l=[11,22,33,44,55,66]
print(l)
print(l[1:-2:1])
print(l[-1:0:-1])
print(l[0:-1:2])
print(l[-1:0:-2])'''



num=[10,20,30,40,[11,22,33,44,[1,2,3,4],55,66,77],50,60,70]
# print(num)
# print(num[1:4])
# print(num[-3::-2])
# print(num[4][0:3])
# print(num[-4][-1:-4:-1])
# print(num[4][4][-1::-1])


'''s={11,22,33,44,45,55}
print(s)'''

#28 july
# sub_dist=['baramati','haweli','karanja','kalamb',['shegaon','khamgaon',['arni','digras'],'jalgaon','malkapur'],'akot','balapur','rampur']
# print(sub_dist[2])
# print(sub_dist[4][0])
# print(sub_dist[4][2][0])
# print(sub_dist[-1:-4:-1])
# print(sub_dist[4][-2::-2])
# print(sub_dist[4][2][-1::-1])

#methods
#append()= it is used to add element at the end of the list

#insert() =>used to add element at particular index
# syntax: insert(index,value)

#append()=> add element at end of list
#iterable=collection (e.g:list,tuple,etc)

# numbers=[11,22,33,44,55]
# numbers.append(66)
# print(numbers)

# numbers=[10,20,40,50,60]
# numbers.insert(2,30)
# print(numbers)


# l=[1,2,3,4,5]
# l.append() 
# l1=[6,7,8,9]
# l.extend(l1)
# print(l)

# numbers=[11,22,33]
# numbers.extend([44,55,66])
# print(numbers)

# students=['kunal','arun','ajay','atul']
# students.append('vijay')
# print(students)

# students.insert(0,'varun')
# students.insert(1,'varun')
# print(students)

# sub_dist=['baramati','haweli','karanja','kalamb',['shegaon','khamgaon',['arni','digras'],'jalgaon','malkapur'],'akot','balapur','rampur']
# sub_dist.append('solapur')
# sub_dist.insert(1,'kolhapur')
# sub_dist[5].append('mumbai')
# sub_dist[5].insert(1,'yewatmal')
# sub_dist[5][3].append('amravati')
# sub_dist[5][3].insert(0,'sangrampur')
# print(sub_dist)

#update
#single ele=> var[index=uvalue]

# l=[11,222,33,44,55]
# l[1]=22
# l[-2]=444

#print(l)

#multiple ele

#var[si:ei:sv]=value

# l=[11,22,333,444,555,66,77,88]
# l[2:-3:1]=[22,33,44]
# l[2:-3:1]=[99]
# l[2:-3:1]="raj"
# l[2:-3:1]=["raj"]
# print(l)

#remove => we can delete data from list
# l=[11,22,33,44,55,66]
# l.remove(55)
# print(l)

# numbers=[11,22,33,44,55,22,66,77]
# numbers.remove(22)
# print(numbers) #remove first occurance

#pop(index) default value=-1,return int
# numbers=[11,22,33,44,55,66,77]
# print(numbers.pop(-3)) #Remove and return item at index (default last), default index -1
# print(numbers)  #Raises IndexError if list is empty or index is out of range.

# numbers=[11,22,33,44,55,66,77]
# print(numbers.pop())
# print(numbers)

# numbers=[10,20,30,40,20,[11,22,33,44,[1,2,3,1,4,5],11,55,66],50,60,70]
# numbers.remove(50)
# #[10, 20, 30, 40, 20, [11, 22, 33, 44, [1, 2, 3, 1, 4, 5], 11, 55, 66], 60, 70]
# numbers.pop(4)
# #[10, 20, 30, 40, [11, 22, 33, 44, [1, 2, 3, 1, 4, 5], 11, 55, 66], 60, 70]
# numbers[-3].pop() #default value(-1)
# #[10, 20, 30, 40, [11, 22, 33, 44, [1, 2, 3, 1, 4, 5], 11, 55], 60, 70]
# numbers[-3].pop(-2)
# #[10, 20, 30, 40, [11, 22, 33, 44, [1, 2, 3, 1, 4, 5], 55], 60, 70]
# numbers[4][4].pop(-3)
# print(numbers)

#29 july

#clear()=> clear all data in list

# l=[11,22,33,44]
# l.clear()
# print(l)

# l=[11,22,33,44]
# #del var[index] =>  single values 
# del l[1]
# print(l)

# l=[11,22,33,44,55,66,77,88,99,100]
# #del var[index]  mutilple values => del var[si:ei:sv]
# del l[1::2]   #[11, 33, 55, 77, 99]
# print(l)

#index
# l=[11,22,33,44,55,66,77,88,99,100]
# print(l.index(77))

# l=[11,22,33,77,44,55,66,77,88,99,100]
# print(l.index(77))
# print(l.index(77,4))

# l=[11,22,33,77,44,55,66,77,88,99,100]
# print(l.count(77))


#sort() =>- sort ele. in ascending order,it is method,

# l=[3,1,2,5,4]
# l.sort()
# print(l)

# l=[3,1,2,5,4]
# l.sort(reverse=True)
# print(l)


"""sort() vs sorted()"""
# l=[3,1,2,5,4]
# print(sorted(l)) #Return a new list containing all items from the iterable in ascending order.
# print(l)
# print(sorted(l))
# l.sort(reverse=False) # Sort the list in ascending order and return None.
# print(l)


# l=[3,1,2,5,4]
# s=sorted(l)
# print(s)

# l=[11,22,33,44]
# l.reverse()
# print(l)

# numbers=[1,2,3,4,[10,20,[1,2,3,4,5,6,7],30,40,50,60,70,],5,6,7,8,9,10]
# print(numbers[3])
# print(numbers[-7][-1])
# print(numbers[-7][-6][-1])
# print(numbers[-5:-2:1])
# print(numbers[3:0:-1])
# print(numbers[-7][-1:-4:-1])
# print(numbers[4][2][-1::-1])
# numbers[4][2].reverse()
# print(numbers)

#sort()
# l=[3,1,2,5,4]
# l.sort() #return None
# print(l) #[1, 2, 3, 4, 5]

#parameter reverse is by default set to False
# l=[3,1,2,5,4]
# print(l.sort(reverse=False)) #return None =>Sort the list in ascending order and return None.
# print(l)

# l=[3,1,2,5,4]
# print(l.sort(reverse=True))
# print(l)

#sorted() #x wrong way
# l=[3,2,4,5,1]
# print(sorted(l)) #[1, 2, 3, 4, 5] returns new list
# print(l)      #[3, 2, 4, 5, 1] 

# l=[3,2,4,5,1]
# s=sorted(l)
# print(s)      #[1, 2, 3, 4, 5] returns new list and original remains as it is
# print(l)      #[3, 2, 4, 5, 1]


#reverse()
# l=[11,22,33,44]
# l.reverse()
# print(l)

# numbers=[1,2,3,4,[10,20,[1,2,3,4,5,6,7],30,40,50,60,70,],5,6,7,8,9,10]
# print(numbers[2])
# print(numbers[4][2][-3])
# print(numbers[4][-3:-6:-1])
# print(numbers[4].index(20))
# # numbers[4][2].reverse()
# # print(numbers)
# print(numbers[4][2][::-1])


l=[11,22,33,77,44,55,66,77,88,99,100]
l.clear()
print(l)

