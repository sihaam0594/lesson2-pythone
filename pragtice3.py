# Exercise 1

# 1.  Print the first student and the last student. Use a negative index for the last one.
# answer
students = ["Amina", "Hassan", "Omar", "Fatima", "Ali"]
print(students[0])
print(students[-1])

# 2. Print "Hassan", "Omar" and "Fatima" with one slice.
# answer
print(students[1:4])

# 3.  Print every second student, starting from "Amina".
# answer
print(students[0:6:2])

# 4.  Change "Omar" to "Ahmed".
# answer
students[2] = "Ahmed"
print(students)

# 5.  Add "Khadija" at the end, and "Yusuf" at position 2. Then print the list.
# answer
students.append("Khadija")
print(students)
students.insert(2,"Yusuf")
print(students)

# Exercise2

# 1.  Remove the mark 65 with remove().
# answer
marks = [78, 92, 65, 88, 70]
# marks.remove(65)
# print(marks)

# 2.  Remove the last mark with pop(), and print it.
# marks.pop(4)
# print(marks)

# 3.  Sort the marks from big to small.
# answer
marks.sort()
print(marks)

# 4.  Print the biggest and the smallest mark.
# answer
biggest = max(marks)
print(biggest)
smallest = min(marks)
print(smallest)

# 5.  Print the position of 88. Then check: is 100 in the list?
position = marks.index(88)
print(position)
print(100 in marks)

# Exercise 3

# 1.  Make an empty list: cart = []
# answer
cart = []
# 2.  Add "milk", "bread" and "eggs" with append().
# answer
cart.append("milk")
print(cart)
cart.append("bread")
print(cart)
cart.append("eggs")
print(cart)

# 3.  Add ["rice", "sugar"] with extend().
# answer
cart.extend(["rice", "sugar"])
print(cart)

# Remove "bread". Then sort the list.
# answer
cart.remove("bread")
print(cart)
cart.sort()
print(cart)

# 5.  Print the list as one string, with a comma between the items
# answer
print(",".join(cart))

# Exercise 4

seats = [
    ["Amina", "Hassan", "Omar"],
    ["Fatima", "Ali", "Khadija"]
]
# 1.  Print the first row.
# answer
print(seats[0])

# 2.  Print "Ali".
# answer
print(seats[1][1])

# 3.  Print the last student of the last row. Use negative indexes
# answer
print(seats[1][-1])

# 4. Change "Omar" to "Yusuf".
# answer
seats [0] [2]= "Yusuf"
print(seats)

# 5.  Add a new row ["Ahmed", "Sahra", "Ilhan"], then print seats[2][1].
# answer
seats.append(["Ahmed", "Sahra", "Ilhan"])
print(seats)
print(seats [2][1])