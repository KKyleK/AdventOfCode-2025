#Whenever the dial crosses 0, increment the count.
# Dial starts at 50. Input file will look like:
#R8
#L10
#...
#if knob is rotated left past 0 or right past 99 it loops.
#password is the number of times the dial hits 0 exactly.

#read input.txt into an array of arrays.
puzzleInput = []
file_path = 'input.txt'


with open(file_path, 'r', encoding='utf-8') as f:
    for line in f:
        direction = line.strip()[0]
        amount = line.strip()[1:]
        puzzleInput.append([direction,amount])

# print(puzzleInput)

#Apply transformations.
current = 50
count = 0
at0 = False
for operation in puzzleInput:
    # print(current)
    # print(operation)
    if operation[0] == 'L':
        current = current - int(operation[1])
        while current < 0:
            if at0 == True:
                count-=1
                at0 = False
            current = 100 + current
            count+=1
    else:
        current = current + int(operation[1])
        while current > 99:
            if at0 == True:
                count-=1
                at0 = False
            current = current - 100
            count+=1
    if current == 0:
        count+=1
        at0 = True

print (count)