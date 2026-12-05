# შექმენით tuple, რომელშიც ერთი და იგივე სიტყვა რამდენჯერმე იქნება გამოყენებული (მაგალითად: "Python", "HTML", "Python", "CSS", "Python"). გამოიყენეთ count() მეთოდი, რათა გაიგოთ, რამდენჯერ გვხვდება კონკრეტული სიტყვა tuple-ში. ასევე გამოიყენეთ index() მეთოდი, რათა იპოვოთ ამ სიტყვის პირველი გამოჩენის ინდექსი.

names = ("Python", "HTML", "Python", "CSS", "python")
x = names.count("python")
print(x)

y = names.index("python")

print(y)
