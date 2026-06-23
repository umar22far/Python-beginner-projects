import random
n = random.randint(1,100)
a = -1
gusses = 1

while(a!=n):
    a = int(input("Enter the number: "))

    if(a>n):
        print("Lower the number please!")
        gusses += 1

    elif(a<n):
        print("Higer the number please!")
        gusses += 1

print(f"U have gussed the number {n} correctly in {gusses} attempts ")
