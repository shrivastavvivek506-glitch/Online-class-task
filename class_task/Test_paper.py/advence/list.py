my_list = [10, 20, 30, 40, 50]

# 1. append() - Add an element
my_list.append(60)
print(my_list)

# 2. insert() - Insert at a specific position
my_list.insert(1, 15)
print(my_list)

# 3. remove() - Remove a specific element
my_list.remove(30)
print(my_list)

# 4. pop() - Remove an element
my_list.pop()
print(my_list)

# 5. sort() - Arrange in ascending order
my_list.sort()
print(my_list)

# 6. reverse() - Reverse the list
my_list.reverse()
print(my_list)

# 7. index() - Find element position
print(my_list.index(20))

# 8. count() - Count occurrences
print(my_list.count(20))

# 9. copy() - Copy the list
new_list = my_list.copy()
print(new_list)

# 10. clear() - Remove all elements
my_list.clear()
print(my_list)