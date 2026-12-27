"""
* Everything is an Object in python
* Objects have 3 features - identity, value, type
* Objects are immutable and mutable in python
"""
sugar_amount = 2
print(f"Initial sugar amount: {sugar_amount}")

# ? Looks like object is mutable but it is actually imumutable
sugar_amount = 12
print(f"Second initial sugar amount: {sugar_amount}")

# * We have to look by identity to define or decide mutability

print(f"ID of 2: {id(2)}")
print(f"ID of 12 : {id(12)}")