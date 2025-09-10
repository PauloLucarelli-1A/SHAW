Pvalue=float(input("Type the buyer's total: "))

if Pvalue >= 100:
    offV=float(Pvalue-(Pvalue/10))
    print("The buyer's total is", offV)
else:
    ("The buyer's total is", Pvalue)