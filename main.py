#1-misol
sonlar = [2, 4, 5, 6]
natija = list(map(lambda x: x * x * x, sonlar))
print(natija)

#2-misol
matn = 'salom dunyo men qaytdim'
birinchi_harflar = [word[0] for word in matn.split()]
print(birinchi_harflar)

#3-misol
numbers = [2, 3, 4, 5, 6]
natija = list(map(lambda x: "juft" if x % 2 == 0 else "toq", numbers))
print(natija)

#4-mmisol
num1 = [1, 2, 3, 4, 5]
num2 = [5, 6, 7 ,8, 9]
natija = list(map(lambda x, y: x * y,num1,num2))
print(natija)

#5-misol
numbers = [3, 4, 5, 6]
siz_kiritgan = int(input("darajani kiriting: "))
natija = list(map(lambda x, :x ** siz_kiritgan, numbers))
print(natija)
