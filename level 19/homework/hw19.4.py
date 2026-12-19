# შექმენით ორი set რიცხვებით: set1 = {1, 2, 3, 4, 5, 6, 7} და set2 = {5, 6, 7, 8, 9, 10}. დაბეჭდეთ ორივე set-ის გაერთიანება, საერთო ელემენტები, ის ელემენტები, რომლებიც მხოლოდ პირველ set-შია და ის ელემენტები, რომლებიც მხოლოდ მეორე set-შია. ასევე შეამოწმეთ, არის თუ არა პირველი set მეორის ქვესიმრავლე.

set1 = {1, 2, 3, 4, 5, 6, 7}
set2 = {5, 6, 7, 8, 9, 10}

set3 = set1.union(set2)
print(set3)

print(set1.intersection(set2))

set1.update(set2)
print(set1)

set4 = set1.difference(set2)
print(set4)

set5 = set2.difference(set1)
print(set5)

