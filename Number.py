def Number(x):
     
    if x%2==0:
        print(f"Even:{x}")
    else:
        print(f"Odd:{x}")
        
digit=int(input("Enter a number:"))

print(Number(digit))