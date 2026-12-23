name = input("Name: ")
drate = float(input("Daily rate: "))
day = float(input("How many days? "))
total = drate * day

print(f"{name}, ang sweldo mo ay P{total:,.2f}")

if total >= 10000:
    print("Solid Cutoff")

else:
    print("Fight! Fight!")