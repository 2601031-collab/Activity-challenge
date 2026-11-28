a=int(input("Enter the mark of Mathematics: "))
b=int(input("Enter the mark of Python: "))
c=int(input("Enter the mark of Chemistry: "))

totalmark=a+b+c

print("Total marks:",totalmark)

average=(a+b+c)/3

print("Average marks:",average)

if average>=80:
    print("Grade A")

elif average>=60:
    print("Grade B")

else:
    print("Grade C") 
