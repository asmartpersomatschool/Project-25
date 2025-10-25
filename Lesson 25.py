#Write a program to return the addition of numbers of two different lists. Then, display a list that is square of numbers of another list. Use the map() function here to get the desired result.
list1 = [1,2,3]
list2 = [4,5,6]
list3 = [7,8,9]
addition_result = list(map(lambda x, y: x+y, list1, list2))
print(f"Addition of numbers from list1 and list2: {addition_result}")
squared_list = list(map(lambda x: x**2, list3))
print(f"Squared numbers of list3: {squared_list}")
#Write a program to return : 1. zipped list from two lists 2. elements of two lists zipped together, but 2nd list in reverse order 3. elements of two lists zipped into a dictionary
list_a = ['a', 'b', 'c']
list_b = [1,2,3]
zipped_list = list(zip(list_a,list_b))
print(f"Zipped list: {zipped_list}")
zipped_reverse = list(zip(list_a, reversed(list_b)))
print(f"Zipped with 2nd list in reverse order: {zipped_reverse}")
zipped_dict = dict(zip(list_a,list_b))
print(f"Zipped into a dictionary: {zipped_dict}")
#Write a program where the value of i begins from 1 and goes to 10. When the value of i becomes 5, force the interpreter to exit the program.
for i in range(1,11):
    print(f"Current value of i: {i}")
    if i == 5:
        print("Value of i is 5. Exiting the program.")
        exit()
    print(i)