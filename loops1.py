Loops in Python::

P1::

count = 0
while (count < 3):
    count = count + 1
    print("Hello Sam")


P2::

count = 0
while (count < 3):
    count = count + 1
    print("Hello Sam")
else:
    print("In Else Block")

P3:: 

count = 0
while (count == 0):
    print("Hello Sam")

P4::

n = 4
for i in range(0, n):
    print(i)


P5::

fruits = ["apple", "banana", "cherry"]
for x in fruits:
  print(x)

P6::

for x in "banana":
  print(x)

P7::

fruits = ["apple", "banana", "cherry"]
for x in fruits:
  print(x)
  if x == "banana":
    break

P8::

fruits = ["apple", "banana", "cherry"]
for x in fruits:
  if x == "banana":
    break
  print(x)

P9::

	
fruits = ["apple", "banana", "cherry"]
for x in fruits:
  if x == "banana":
    continue
  print(x)

P10::

for x in range(6):
  print(x)

P11::

for x in range(2, 6):
  print(x)

P12::

for x in range(2, 30, 3):
  print(x)


P13::

for x in range(6):
  print(x)
else:
  print("Finally finished!")

P14::

for x in range(6):
  if x == 3: break
  print(x)
else:
  print("Finally finished!")

P15::

adj = ["red", "big", "tasty"]
fruits = ["apple", "banana", "cherry"]

for x in adj:
  for y in fruits:
    print(x, y)


P16::

languages = ['Swift', 'Python', 'Go']

# access elements of the list one by one
for lang in languages:
    print(lang)


P17::

languages = ['Swift', 'Python', 'Go']

# Start of loop
for lang in languages:
    print(lang)
    print('-----')
# End of for loop

print('Last statement')

P18::

language = 'Python'

# iterate over each character in language
for x in language:
    print(x)

P19::

# iterate from i = 0 to i = 3
for i in range(4):
    print(i)

P20::

digits = [0, 1, 5]

for i in digits:
    print(i)
else:
    print("No items left.")

P21::

languages = ['Swift', 'Python', 'Go']

# using _ for placeholder variable
for _ in languages:
    print('Hi')

P22::

# outer loop 
for i in range(2):
    # inner loop
    for j in range(2): 
        print(f"i = {i}, j = {j}")
  

P23::

# outer loop 
for i in range(2):
    # inner loop
    for j in range(2): 
        print(f"i = {i}, j = {j}")
  

P24::

# Print numbers until the user enters 0
number = int(input('Enter a number: '))

# iterate until the user enters 0
while number != 0:
    print(f'You entered {number}.')
    number = int(input('Enter a number: '))

print('The end.')


P25::

age = 32

# The test condition is always True
while age > 18:
    print('You can vote')

P26::

age = 32
    
# the test condition is always True
while True:
    print('You can vote')

P27::

while True:
    user_input = input('Enter your name: ')

    # terminate the loop when user enters end
    if user_input == 'end':
        print(f'The loop is ended')
        break  

    print(f'Hi {user_input}')

P28::

counter = 0

while counter  <  2:
    print('This is inside loop')
    counter = counter + 1
else:
    print('This is inside else block')

P29::

for i in range(5):
    if i == 3:
        break
    print(i)

P30::

for i in range(5):
    if i == 3:
        continue
    print(i)


