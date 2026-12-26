bill = float(input("Magkano ang bill? "))
tip = int(input("Ilang percent ang tip? "))
numb_share = int(input("Ilan kayong maghahati? "))
total_tip = bill * tip / 100
total_bill = bill + total_tip
each_share = total_bill / numb_share

print(f"Tip: ₱{total_tip:.2f}")
print(f"Total: ₱{total_bill:.2f}")
print(f"Bawat isa: ₱{each_share:.2f}")

rounded_share = -(-total_bill // numb_share)
sobra = rounded_share * numb_share - total_bill

print(f"Bayad ng bawat isa (rounded): ₱{rounded_share:.0f}")
print(f"Sobra: ₱{sobra:.2f}")
