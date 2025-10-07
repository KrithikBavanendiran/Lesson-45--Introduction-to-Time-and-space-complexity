print("Method 1")
def method1(n,m):
    return n*m
print(method1(5,6))

print("Method 2")
def method2(n,m):
    prod=0
    for i in range(1,m+1):
        prod+=5
    return prod
print(method2(5,6))
