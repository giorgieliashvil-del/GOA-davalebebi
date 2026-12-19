# მომხმარებელს შემოაყვანინეთ 10 რიცხვი და შეინახეთ თითოეული მასივში, თქვენი დავალებაა რომ ამ მასივიდან წაშალოთ დუბლიკატები (განმეორებითი ელემენტები) და დაბეჭდოთ ტერმინალში მასივი უნიკალური ელემენტებით.

numbers = []

for i in range(10):
    num = int(input("please enter your number: "))
    numbers.append(num)

unique = set(numbers)
print(unique)

