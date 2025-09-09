n=5
# 1.hallow square
for i in range(n+1):
    for j in range(n+1):
        if(i==0 or i==n or j==0 or j==n):
            print(f"*",end=" ")
        else:
            print(f" ",end=" ")
    print()
print()
#2.hallow rhombus   
p = n
q = 2 * n
for i in range(n):
    for j in range(2 * n):
        if (j > p and j < q):
            print(f"*", end=" ") # Changed end="" to end=" "
        else:
            print(f" ", end=" ")
    if (i < n):
        p, q = p - 1, q - 1
    print()
print()
print()
#3.square pattern
for i in range(n):
    for j in range(n):
        if(i==j and i==n//2 and j==n//2):
                print(f"0",end=' ')
        else:
                print(f"1",end=' ')
    print()
print()
print()
n=5
dimension=2*n-1
#4.number pattern square
for i in range(dimension):
    for j in range(dimension):
      min_dist=min(i,j,dimension-1-i,dimension-1-j)
      final=n-min_dist
      print(f"{final}",end=" ")
    print()
print()
print()
#5.right angle triangle
for i in range(n):
    for j in range(i + 1):
        print("*", end=" ")
    
    print()
print()
print()
    
                
