count = int(input())          
target_len = int(input())    
replacement_char = input()   

words = []
for _ in range(count):
    words.append(input())

result = []
for word in words:
    new_word = word[:-3] + replacement_char * 3
    result.append(new_word)

print(result)


