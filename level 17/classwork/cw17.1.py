# შექმენით tuple სადაც შეინახავთ მინიმუმ 10 ელემენტს, თქვენი დავალებაა რომ მთლიანი tuple დაშალოთ მნიშვნელობებად, პირველი ორი და ბოლო ორი შეინახოთ სპეციფიკურ ცვლადებში და დანარჩენი შუა ელემენტები rest ოპერატორის დახმარებით მასივში.


ages = (34, 10, 64, 75, 16.2, 34, 96, 20, 30, 15)

first, second, *rest, second_to_last, last = ages 

print(first)
print(second)
print(second_to_last)
print(last)
print(rest)


