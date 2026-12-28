# Lists - similar to Arrays in other programming language 
students = ["John", "Mark", "Matthew"]
disciples = ["James", "Judas", "Luke"]
students.append("Peter") # Adds at the very end of the list 
print(f"Students are : {students}")
students.remove("Mark") # Removes the object if present in the list 
print(f"Students are : {students}")
disciples.extend(students) # Adds all the elements to the called extend list 
print(f"Disciples are : {disciples}")
disciples.insert(0, "Jesus")

last_disciple = disciples.pop() # Removes the last element of the list 
print(last_disciple)

disciples.reverse() # Reverses the entire list 
disciples.sort() # Sorts the list 

# Operator overloading
print(students + disciples) # Concatenates the two lists
