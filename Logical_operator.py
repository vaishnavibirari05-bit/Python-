

# # Line 1 (already valid)
# print(not True and 31 > 34 or not (32 > 21 and True) and not (True or 561-0))

# # Line 2 (fixed 010 → 10)
# print(not(0) and 34 > 34 or not (32 > 21 and not False) and not (False or 10))

# # Line 3 (added missing operators)
# print(("Ram" "ram") and (8 > 0) and (341 > 34) or not (32 > 21 and not True) and not (True or 56 - 10))

# # Line 4 (added missing operators)
# print(not False and (341 > 34) or not (int("32") >= 21 and not True) and not (True or 8.1 < 10))

# # Line 5 (fixed invalid identifiers and operators)
# print(not False and (34 < 50) or not (32 >= 21 and not ("Sahil" == "Sahil")) and not (True or 56 + (1-8)))
# # Logical Operators in Python – 10 Practice Programs

# ### 1. AND Operator
# ```python
# a = 10
# b = 20

# print(a > 5 and b > 10)
# ```

# ### 2. OR Operator
# ```python
# a = 10
# b = 5

# print(a > 15 or b < 10)
# ```

# ### 3. NOT Operator
# ```python
# a = 10

# print(not(a > 5))
# ```

# ### 4. Check Both Numbers Are Positive
# ```python
# a = 10
# b = 20

# if a > 0 and b > 0:
#     print("Both are positive")
# else:
#     print("Both are not positive")
# ```

# ### 5. Check Number Between 1 and 100
# ```python
# num = int(input("Enter a number: "))

# if num >= 1 and num <= 100:
#     print("Number is between 1 and 100")
# else:
#     print("Number is outside the range")
# ```

# ### 6. Check Voting Eligibility
# ```python
# age = int(input("Enter your age: "))

# if age >= 18:
#     print("Eligible for voting")
# else:
#     print("Not eligible for voting")
# ```

# ### 7. Check Number Is Divisible by 5 or 10
# ```python
# num = int(input("Enter a number: "))

# if num % 5 == 0 or num % 10 == 0:
#     print("Divisible")
# else:
#     print("Not divisible")
# ```

# ### 8. Check Number Is Not Zero
# ```python
# num = int(input("Enter a number: "))

# if not(num == 0):
#     print("Number is not zero")
# else:
#     print("Number is zero")
# ```

# ### 9. Check Username and Password
# ```python
# username = input("Enter username: ")
# password = input("Enter password: ")

# if username == "admin" and password == "1234":
#     print("Login successful")
# else:
#     print("Invalid username or password")
# ```

# ### 10. Check Student Pass
# ```python
# m1 = int(input("Enter first subject marks: "))
# m2 = int(input("Enter second subject marks: "))

# if m1 >= 35 and m2 >= 35:
#     print("Student is pass")
# else:
#     print("Student is fail")
# ```
