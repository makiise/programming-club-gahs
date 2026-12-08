a=input("Whats your name? ")
b=int(input("How old are you? "))
c=int(input("How tall are you in cm? "))
print("===Ticket===")
print("Visitor:",a,)
if b<7:
    print("Ticket: Free")
elif b<17:
    print("Ticket: 5 lari")
else:
    print("10 Lari")

if c>=120:
    print("you can ride the roller coaster!")
else:
    print("aw man ur to short to ride the roller coaster, maybe next year")

d=input("wait do u know the secret code? ")
if d=="vip":
    print("Hello special vip, u get to skip all the lines!")
else:
    print("Guess ur not a vip customer")
