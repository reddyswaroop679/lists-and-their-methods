# # # List 
# # marks1 = 98.5
# # marks2 = 45.6
# # marks3 = 89.9
# # marks4 = 46.3 

# # marks = [98.5,45.6,89.9,46.3] #marks[0], marks[1], marks[2], marks[3]
# # print(marks)
# # print(type(marks))
# # print(marks[0])
# # print(marks[3])

# # # 1st.) Append method (append.()):-
# # usually used for adding an element to the end of the following lists
# # list = [1,2,3,4,5,6]
# # list.append(9)
# # print(list)

# 2nd.) Sort method (sort.()):-
# # sort method (both in ascending and descending order)
# # list = [1,8,7,3,4,5,6]
# # list.sort() #sorts an entire list into Ascending order
# # print(list)
# # list.sort(reverse=True) #sorts an entire list into Descending order  
# # print(list)
# # # If a list includes string based value in alpha form, 
# # # it'll take first and earlier aplhabet letter to sort the list into ascending or descending order 
# # # for example 
# # lists = ['a','e','i','y','f']
# # lists.sort()
# # print(lists)
# # lists.sort(reverse= True)
# # print(lists)

# 3rd.) Reverse string method (reverse()):-
# # reverse string method which reverses an entire given list by a programmer or a user 

# # list = [1,2,3,9,8,4,5,6]
# # print(list)
# # list.reverse()
# # print(list)

# #4th.)  Insert method (insert()):-
# # a method where we have to insert a data or a value to a specific index value inside the list 

# list = [1,2,3,4,5,6]
# list.insert(3,13)
# print(list)

# 5th.) remove method (remove.()) and Pop method (pop.()):-
# method where we can remove a particular value from the list from an list
# remove method removes the first occurence of the element 
# whereas pop method removes the element according to the given index number address 


# list = [1,2,3,9,4,5,6]
# list.pop(3)
# print(list)
# list = [1,2,3,3,9,4,5,6]
# # list.remove(3)

# 6th.) Mini max method (min() , max()):-
# mini max is a method in a list that displays the minimum (mini) and maximum (max) values in the list 
# list = ["Swaroop", "Jay", "Kaarunik", "Swanand", "Rupesh", "Om", "Waghmare"]
# print(min(list))
# print(max(list))

# 7th.) Len method :-
# len method measures the total number of elements available in the list.
# counting starts from one

# list1 = [1,2,3,4,5,6,7,8,9]
# print(len(list1))

# 8th.) copy() method:-
# copy method is generally used to make a dupplicate copy of the orginal list and later we can modify 
# the duplicate list as per programmers needs wihtout disturbing or altering the orignal list.

# orignal = ["swaroop", "jay", "kaarunik", "rupesh","swanand", "om"]
# duplicate = orignal.copy()
# duplicate.append("waghmare")
# print("Orignal : ", orignal)
# print("Duplicate : ", duplicate)


# 9th.) extend() method:-
# it is generally used to merge two list together as one

# list1 = ["Tomato", "Carrot", "Eggplant"]
# list2 = ["Bread", "Milk", "Eggs"]
# list1.extend(list2)
# print(list1)

#10th.) sum() method:-
# sum method is used in list to display the sum of total integer or float values
#  by adding each and every element in the list.

# list1 = [100, 200,1000,1200,2000,300]
# print(list1)
# print(sum(list1))

