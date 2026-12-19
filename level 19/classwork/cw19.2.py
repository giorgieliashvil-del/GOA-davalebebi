# თქვენი დავალებაა მოიყვანოთ 2-2 მაგალითი დღეს ნასწავლ მეთოდებზე (.remove(), .add(), .union(), .intersection(), .difference() და .symmetric_difference()), ასევე თითოეული მეთოდი ახსენით კომენტარების სახით.



x = {1, 2, 3, 4, 5, 6}
y = {5, 6, 7, 8, 9, 10}


print(x.difference(y))
print(y.difference(y))

x.add(11)
print(x)
y.add(12)
print(y)

x.remove(5)
print(x)
y.remove(9)
print(y)


print(x.union(y))



print(x.symmetric_difference(y))  

print(x.intersection(y))
