print("Please enter a character.", end=" ")

c = input()

if len(c)>1:
    print("\n Invalid Input!")
else:
    if c>='a' and c<='z':
        print("\n\"" +c+ "\" is an alphabet")
    elif c>='A' and c<='Z':
        print("\n\"" +c+ "\" is an alphabet")
    else:
        print("This is not a alphabet character")