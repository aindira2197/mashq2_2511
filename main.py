#1-misol
royxat = [15, 5, 14, 70, 29, 25, 35, 7, 140]

natija = list(filter(lambda x: x % 5 == 0 and x % 7 == 0, royxat))
print(natija)

#2-misol
royxat = [105, 50, 14, 701, 2900, 25, 10, 790]

natija = list(filter(lambda x: str(x).endswith("0"), royxat))
print(natija)

#3-misol
sozlar = ["itparkdagi", "dasturbek", "professional", "bolalar", "mayli", "qizlar"]

natija = list(filter(lambda s: len(s) % 2 == 0, sozlar))
print(natija)
