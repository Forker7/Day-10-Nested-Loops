sentence = input("Enter a Sentence: ")
letter = input("Enter a Letter: ")
count = 0

for char in sentence:
    if char == letter:
        count+= 1
    
print("The letter repeats ",count," times")