#8520
x = int(input())
if x < 5:
    y = x*x - 3*x + 4
else:
    y = x + 7
print(y)
#915
a, b, c = map(int, input().split())

if (a**2 + b**2 == c**2 or 
    a**2 + c**2 == b**2 or 
    b**2 + c**2 == a**2):
    
    print("YES")
else:
    print("NO")
#923
month = int(input())

if 3 <= month <= 5:
    print("Spring")
elif 6 <= month <= 8:
    print("Summer")
elif 9 <= month <= 11:
    print("Autumn")
else:
    print("Winter")
#8242
n = int(input())
if n == 0:
   print("Zero")
elif n > 0:
    print("Positive")
else:
    print("Negative")
#928
input()
arr = list(map(int, input().split()))

print(max(arr) + min(arr))
#7830
N = int(input())
arr = list(map(int, input().split()))

print(max(arr))
#8932
a, b = map(int, input().split())

for i in range(a, b + 1):
    print(i, end=" ")
#8935
a, b = map(int, input().split())

for i in range(a, b + 1):
    if i % 2 != 0:
        print(i, end=" ")
#622
n = int(input().strip())
dasd = bin(n)
birler = dasd.count('1')
print(birler)
#1606
n = int(input())
n = str(n)
if n[0] == '-':
    f = int(n[1])
else:
    f = int(n[0])
m = int(n[-1])
print(f + m)
#8979

soz = input("")

a_herfleri = []

for herf in soz:
    if herf == "a":
        a_herfleri.append(herf)
    
if a_herfleri == []:
    print("-1")
else:
    print(a_herfleri)
#8979

soz = input("")

a_herfleri = []

for herf in soz:
    if herf == "a":
        a_herfleri.append(herf)
    
if a_herfleri == []:
    print("-1")
else:
    print(a_herfleri)



