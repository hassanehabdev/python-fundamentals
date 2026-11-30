
# Python Error Handling and Exceptions Exercises
# Lesson 33
#
# This file contains reviewed solutions covering:
# - try and except blocks
# - Common Python exceptions
# - String operations
# - Functions and lists
# - Dictionary operations


# ============================================================
# Lesson 33 – Error Handling and Exceptions
# ============================================================


# Exercise 1: Handle ZeroDivisionError when dividing two numbers.

try:
    num1 = int(input("Enter the first number: "))
    num2 = int(input("Enter the second number: "))

    result = num1 / num2

    print("Result:", result)

except ZeroDivisionError:
    print("Error: Cannot divide by zero.")


# Exercise 2: Handle ValueError when converting a string to an integer.

try:
    num_str = input("Enter a number: ")
    num = int(num_str)

    print("Number entered:", num)

except ValueError:
    print("Error: Invalid input. Please enter a valid number.")


# Exercise 3: Handle IndexError when accessing an invalid list index.

try:
    my_list = [1, 2, 3]

    print("Element at index 3:", my_list[3])

except IndexError:
    print("Error: Index out of range.")


# Exercise 4: Handle ValueError when converting user input to a float.

try:
    user_input = input("Enter a float number: ")
    float_num = float(user_input)

    print("Float number:", float_num)

except ValueError:
    print("Error: Invalid input. Please enter a valid float number.")


# Exercise 5: Handle AttributeError when accessing a non-existent attribute.

class MyClass:
    pass


my_object = MyClass()

try:
    print("Value of attribute 'name':", my_object.name)

except AttributeError:
    print("Error: Attribute not found.")


# Exercise 6: Handle TypeError when concatenating incompatible types.

try:
    text = "Hassan"
    num = 10

    result = text + num

    print("Result:", result)

except TypeError:
    print("Error: Incompatible types for operation.")


# Exercise 7: Handle IndexError when accessing an out-of-range index.

try:
    my_list = [1, 2, 3, 4]

    print("Element at index 4:", my_list[4])

except IndexError:
    print("Error: Index out of range.")


# Exercise 8: Calculate string length using two different methods.

s = "Hello, World!"

# Method 1: Using len()
print("Length of the string (Method 1):", len(s))

# Method 2: Using a loop
count_characters = 0

for char in s:
    count_characters += 1

print("Length of the string (Method 2):", count_characters)


# Exercise 9: Find the longest word in a list and return its length.

def longest_word(words_list):

    if not words_list:
        return None, 0

    longest = words_list[0]
    max_length = len(longest)

    for word in words_list:
        current_length = len(word)

        if current_length > max_length:
            max_length = current_length
            longest = word

    return longest, max_length


words_list = ["Python", "Programming", "is", "fun"]

longest, max_length = longest_word(words_list)

print("Longest word:", longest)
print("Length of the longest word:", max_length)


# Exercise 10: Count character occurrences in a string using a dictionary.

def count_repeated_characters_in_string(text):

    my_dict = {}

    for char in text:
        if char not in my_dict:
            my_dict[char] = 1
        else:
            my_dict[char] += 1

    return my_dict


input_string = "hello"

result = count_repeated_characters_in_string(input_string)

print("Sample String:", input_string)
print("Repeated Character Counts:", result)
