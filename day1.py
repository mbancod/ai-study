name = input("Pangalan mo? ")
hours = float(input("Ilang oras ka magaaral kada araw? "))
total = hours * 7

print("Go {name}! {total} Hours ka this week")

if total < 7:
    print("Kaya pa yan, dagdagan natin!")
else:
    print("Solid, tuloy mo lang!")