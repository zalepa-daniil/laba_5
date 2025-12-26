numbers = list(map(int, input().split()))
n = int(input())

for num in numbers:  
    if num == n or num == 0:
        break

    if num % 2 == 0: 
        print(num, end=" ")


        

