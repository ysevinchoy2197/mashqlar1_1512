#1-misol
yosh = int(input("Yoshingizni kiriting: "))

if 0 <= yosh <= 6:
    print("Bog‘cha")
elif 7 <= yosh <= 17:
    print("Maktab")
elif 18 <= yosh <= 22:
    print("Universitet")
elif yosh >= 23:
    print("Ishlaydi")
else:
    print("Noto‘g‘ri yosh kiritildi")

#2-misol
a = int(input("1-sonni kiriting: "))
b = int(input("2-sonni kiriting: "))
c = int(input("3-sonni kiriting: "))

musbat_soni = 0

if a > 0:
    musbat_soni += 1
if b > 0:
    musbat_soni += 1
if c > 0:
    musbat_soni += 1

if musbat_soni == 3:
    print("Hammasi musbat")
elif musbat_soni == 2:
    print("Ikkitasi musbat")
elif musbat_soni == 1:
    print("Bittasi musbat")
else:
    print("Musbat yo‘q")

#3-misol
oy = int(input("Oy raqamini kiriting (1–12): "))

if oy == 12 or oy == 1 or oy == 2:
    print("Qish")
elif oy == 3 or oy == 4 or oy == 5:
    print("Bahor")
elif oy == 6 or oy == 7 or oy == 8:
    print("Yoz")
elif oy == 9 or oy == 10 or oy == 11:
    print("Kuz")
else:
    print("Xato oy")


#4-misol
baho = int(input("Bahoni kiriting (0–100): "))

if 90 <= baho <= 100:
    print("A’lo")
elif 75 <= baho <= 89:
    print("Yaxshi")
elif 60 <= baho <= 74:
    print("Qoniqarli")
elif 0 <= baho <= 59:
    print("Qoniqarsiz")
else:
    print("Noto‘g‘ri baho kiritildi")

#5-misol
yosh = int(input("Yoshingizni kiriting: "))

if 0 <= yosh <= 6:
    print("Bog‘cha")
elif 7 <= yosh <= 17:
    print("Maktab")
elif 18 <= yosh <= 22:
    print("Universitet")
elif yosh >= 23:
    print("Ishlaydi")
else:
    print("Noto‘g‘ri yosh kiritildi")
