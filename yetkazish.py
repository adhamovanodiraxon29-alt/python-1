buyurtma = int(input("buyurm miqdorini kiriting:"))
masofa = int(input("masofani kiriting"))
if masofa <= 0:
print("masofa notogri kiritilgan")
elif buyurtma >= 200000:
print("yetkazib berish bepul")
elif buyurtma <= 5:
print("yetkazib berish narxi 10000 som:")
else:
print("yetkazib berish narxi 20000 som")