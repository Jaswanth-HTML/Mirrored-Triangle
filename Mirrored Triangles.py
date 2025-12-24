def mirrored_triangle(n):
    for i in range(1, n + 1):
        print("  " * (n - i), end="")
        
        for j in range(1, i + 1):
            print(j, end=" ")
            
        print()

rows = int(input("Enter number of rows:- "))
mirrored_triangle(rows)