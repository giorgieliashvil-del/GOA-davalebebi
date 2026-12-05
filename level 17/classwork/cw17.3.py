# შექმენით tuple სადაც შეინახავთ მინიმუმ 5 სახელს, თქვენი დავალბეაა, რომ მეორე ინდექსზე მდგომი სახელი ჩაანაცვლოთ თქვენი სახელით.


names = ("Gega", "Saba", "Luka", "Levani", "Nika")

temp_list = list(names)

temp_list[2] = "Giorgi"

names = tuple(temp_list)

print(names)
