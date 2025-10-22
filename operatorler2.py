import random

operatorler = ["+", "-", "*", "/", "**", "%", "//"]  # aritmetiksel operator havuzu

operator = random.sample(operatorler, 3)

soru = str(random.randint(1, 10)), operator[0], str(random.randint(1, 10))

print(type(soru))
print(soru)

ayirici = ""

soru = ayirici.join(soru)

print(soru)

cevap = input("cevab? giriniz")

if str(eval(soru)) == cevap:
    print("do?ru cevap")
else:
    print("yanl?? cevap")