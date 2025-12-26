word1 = input().lower()
word2 = input().lower()

word1 = word1.replace("-", "")
word2 = word2.replace("-", "")

list1 = sorted(word1)
list2 = sorted(word2)

if list1 == list2:
    print("True")
else:
    print("False")