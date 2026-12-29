article = input("Article : ")
prix = float(input("Prix : "))
quantite = int(input("Quantite : "))
remise = float(input("Remise en % : "))
total = prix * quantite
remise = total * 10/ 100
payer = total - remise 
print(f"{quantite} * {article}")
print(f"total : {total:.2f} DH")
print(f"remise : {remise:.2f} DH")
print(f"payer : {payer:.2f} DH")