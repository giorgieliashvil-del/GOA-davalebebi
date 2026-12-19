# შექმენით ორი set, რომლებშიც შეინახავთ თქვენი საყვარელი ფილმების სახელებს (თითოეულში მინიმუმ 5 ფილმი). დაამატეთ ორივე set-ში ერთი ახალი ფილმი, წაშალეთ ერთ-ერთი ფილმი პირველი set-იდან და დაბეჭდეთ საბოლოოდ მიღებული ორივე set და მათი გაერთიანება.

movies1 = {"fast_and_furios", "Inception", "Knives Out", "Warrior", "Parasite"}
movies2 = {"Interstellar", "Sherlock Holmes", "The_Pursuit_of_Happyness", "John Wick", "The_Dark_Knight"}


movies1.add("Creed")
movies2.add("Rocky")
print(movies1)
print(movies2)
movies1.remove("Inception")

movies3 = movies1.union(movies2)

print(movies3)

