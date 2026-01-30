import math

##### PROBLEM 1

#A 8 + 2 * (3**2 - 4) / 2
a = 8 + 2 * (3**2 - 4) / 2

# 1     (3**2 - 4)                          P
# 2     3**2 = 9                            E
# 3     (9 - 4) = 5                         S
# 4     8 + 2 * 5 / 2
# 5     2 * 5 = 10                          M
# 6     8 + 10 / 2      
# 7     10 / 2 = 5                          D
# 8     8 + 5 = 13                          A

#B ((6 + 4)/ 2) * 5 - 3**2 + (8 - 5 * 2)
a = ((6 + 4) / 2) * 5 - 3**2 + (8 - 5 * 2)

# 1     ((6 + 4) / 2)                       left most P
# 1.5   (6 + 4)                             P
# 2     6 + 4 = 10                          A
# 3     (10 / 2) = 5                        D
# 4     5 * 5 - 3**2 + (8 - 5 * 2)
# 5     (8 - 5 * 2)                         P
# 6     5 * 2 = 10                          M
# 7     (8 - 10) = -2                       S
# 8     5 * 5 - 3**2 + -2               
# 9     3**2 = 9                            E
# 10    5 * 5 - 9 + -2
# 11    5 * 5 = 25                          M
# 12    25 - 9 + -2
# 13    25 - 9 = 16                         S
# 14    16 + -2 = 14                        A

#C (12/(2**2 +2)) * (3 + 5) - 7
a = (12 / (2**2 + 2)) * (3 + 5) - 7

# 1     (12 / (2**2 + 2))                   left most P
# 1.5   (2**2 + 2)                          P
# 2     2**2 = 4                            E
# 4     (12 / (4 + 2))
# 5     4 + 2 = 6                           P followed by A
# 6     (12 / 6) = 2                        D
# 7     2 * (3 + 5) - 7     
# 8     (3 + 5) = 8                         P
# 9     2 * 8 - 7
# 10    2 * 8 = 16                          M
# 11    16 - 7 = 9                          S

#D 15 - 3 * (4 + 6) / 3**2 + 8
a = 15 - 3 * (4 + 6) / 3**2 + 8

# 1     (4 + 6) = 10                        left most P
# 2     15 - 3 * 10  / 3**2 + 8
# 3     3**2 = 9                            E
# 4     15 - 3 * 10 / 9 + 8
# 5     3 * 10 = 30                         left most MD in this case M
# 6     15 - 30 / 9 + 8
# 7     30 / 9 ~= 3.33                      D
# 8     15 - 3.33 + 8
# 9     15 - 3.33 ~= 11.67                  S
# 10    11.67 + 8 = 19.67                   A

#E (5 * (6 - 4)**2 + 2) / (2 + 3**2) - 10/ 2**2 + 2
a = (5 * (6 - 4)**2 + 2) / (2 + 3**2) - 10 / 2**2 + 2

# 1     (5 * (6 - 4)**2 + 2)                left most P
# 2     (6 - 4) = 2                         P
# 3     (5 * 2**2 + 2) 
# 4     (2)**2 = 4                          E 
# 5     (5 * 4 + 2)
# 6     5 * 4 = 20                          M   
# 7     20 + 2 = 22                         A  
# 8     22 / (2 + 3**2) - 10 / 2**2 + 2
# 9     (2 + 3**2)                          left most P
# 10    3**2 = 9                            E
# 11    (2 + 9)                             A
# 12    2 + 9 = 11                          A    
# 13    22 / 11 - 10 / 2**2 + 2   
# 14    2**2 = 4                            E
# 15    22 / 11 - 10 / 4 + 2
# 16    22 / 11 = 2                         D
# 17    2 - 10 / 4 + 2
# 18    10 / 4 = 2.5                        D
# 19    2 - 2.5 + 2
# 20    2 - 2.5 = -0.5                      S
# 21    -0.5 + 2 = 1.5                      A

##### PROBLEM 2
# a Given the string “Monty Python”:
a = 'Monty Python'
    # i  Write an expression to print the first character
i = a[0]

    # ii Write an expression to print the last character.
ii = a[-1]

    # iii Write an expression including len() to print the last character
iii = a[len(a) - 1]   

    # iv  Write an expression that prints “Monty”
iv = a.find(' ')
iv = a[:iv]

 # b
  # 2 Given the string "homebody":
s = 'homebody'
    # Write an expression using slicing to print "home".
x = s[:4]
print(x)

    # Write an expression using slicing to print "body".
x = s[4:]
print(x)

  # 3 Given a string S with even length:
s = 'lool'
    # Write an expression to print out the first half of the string.
l = int(len(s) / 2)
x = s[:l]
print(x)
    # Write an expression to print out the second half of the string.
x = s[l:]
print(x)

  # 4 Given a string S with odd length:
s = 'racecar'
    # Write an expression to print the middle character.
l = int(len(s) / 2)
x = s[l: l + 1]
print(x)
    # Write an expression to print the string up to but not including the middle character (i.e., the first half of the string).
x = s[:l]
print(x)
    # Write an expression to print the string from the middle character to the end (not including the middle character).
x = s[l + 1:]
print(x)

  # 8 The plus sign (+) is overloaded in Python. 
  # Explain why 5+4 equals 9, '5' + '4' equals '54' and 5 + 4.0 equals 9.0.
  
  # becuase python is a language that was built to be flexible the people who built probably thought it would be a convenient feature
  # normally you cant add integers and floats in languages like C, C++, and Java, but when you do in python the interger is casted
  # as a float so that whatever remaining value on the other float, regardless of what it is (0.0, 0.1, 0.0001), is still retained.


  
  # 11 (String operators) The Monty Python comedy troupe has a famous skit set in a restaurant whose menu is predominately Spam®—a canned meat mixture of ham and pork. 
  # One menu entry was “Spam, Spam, Spam, Spam, Spam, baked beans, Spam, Spam, Spam, and Spam.” 
  # Write a Python string expression using both the concatenation (+) and repetition (*) string operators to form that menu entry.

#ans:
x = 'Spam, '
y = 'baked beans, '
s = x * 5 + y + x * 5  + 'and Spam.'
print(s)

  # 13 
    # We know that writing the following code:
    # print("I like writing in Python.")
    # print("It is so much fun.")
    # Will result in:
    # I like writing in Python.
    # It is so much fun.
    # can you manage to do this same task with only one line of code?

#ans:
print('I like writing in Python.\nIt is so much fun.')

  # 15 It is possible to combine string methods in one expression. Given the expression s="CAT", what is s.upper().lower()?

#ans:
# yes

  # 17 Two string methods find where a character is in a string: find and index.

    # a. Both work the same if a character is found, but behave differently if the character is not found. 
    # Describe the difference in how they behave when the character is not found.

#ans:
# find returns -1, index raises an exception.

    # b. The find and index methods are not limited to finding single characters. 
    # They can search for substrings. Given s = "Topkapi", what does s.find("kap") print? Describe the rule for what find prints.
#ans:
# find returns the index of the beginning of the substring that is found in the string


  # 27 (Reversing a string) Given a string, say X = ‘Alan Turing’, write an expression to reverse it to get a string, Y = ‘gniruT nalA’.
x = 'Alan Turing'
#ans:
x = x[::-1]
print(x)