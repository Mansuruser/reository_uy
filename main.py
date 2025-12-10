# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.

# 1
# def salom_ber():
#     print("Salom!")
# salom_ber()

# 2
# def salom_ber_ism(ism):
#     print(f"Salom, {ism}")
# salom_ber_ism("Ali")

# 3
# def yigindi(a, b):
#     print(a + b)
# yigindi(4, 5)

# 4
# def eng_katta(a, b, c):
#     return max(a, b, c)
# print(eng_katta(7, 10, 5))

# 5
# def kvadrat(x):
#     return x * x
# print(kvadrat(7))

# 6
# def yosh_tekshir(yosh):
#     if yosh < 18:
#         print("Siz yosh ekansiz")
#     else:
#         print("Muvaffaqiyatli!")
# kiritilgan_yosh = int(input("Yoshingizni kiriting: "))
# yosh_tekshir(kiritilgan_yosh)

# 7
# def birlashtir(a, b, c, d):
#     print(a, b, c, d)
#
# birlashtir("Salom", "Brat", "!", "Xush kelibsiz")

# 8
# def belgilar_soni(matn):
#     return len(matn)
#
# print(belgilar_soni("Salom"))

# 9
# def juftmi(son):
#     if son % 2 == 0:
#         print("Juft")
#     else:
#         print("Toq")
#
# juftmi(7)

# 10
# def takrorla(matn, n):
#     for _ in range(n):
#         print(matn)
#
# takrorla("Salom", 3)

# 11
# def chiqar(*args):
#     for x in args:
#         print(x)
#
# chiqar(1, 2, "salom", 5)

# 12
# def yigindi_args(*args):
#     return sum(args)
#
# print(yigindi_args(3, 4, 5))

# 13
# def eng_katta_args(*args):
#     return max(args)
#
# print(eng_katta_args(3, 7, 15, 8))

# 14
# def matn_qosh(*args):
#     return "".join(args)
#
# print(matn_qosh("Sa", "lom", "!", " Do`stim"))

# 15
# def turlar(*args):
#     for x in args:
#         print(type(x))
#
# turlar(5, "salom", 2.5, True)

# 16
# for i in range(1, 11):
#     print(i)

# 17
# for i in range(2, 101, 2):
#     print(i)

# 18
# sonlar = []
# for i in range(5):
#     son = int(input("Son kiriting: "))
#     sonlar.append(son)
#
# print("O‘rtacha:", sum(sonlar)/5)

# 19
# matn = "salom"
# for x in matn:
#     print(x)

# 20
# i = 1
# while i <= 20:
#     print(i)
#     i += 1

# 21
# parol = "1234"
# kirit = ""
#
# while kirit != parol:
#     kirit = input("Parolni kiriting: ")
#
# print("To‘g‘ri parol!")

