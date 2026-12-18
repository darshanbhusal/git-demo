# numbers = [1, 2, 3]
# squares = []
# for n in numbers:
# 	squares.append(n ** 2)
# print(squares)
# # [1, 4, 9]​


# numbers = [1, 2, 3]
# squares = [n ** 2 for n in numbers]
# print(squares)
# # [1, 4, 9]​


# numbers = [1, 2, 3, 4, 5, 6]
# even_squares = [n ** 2 for n in numbers if n % 2 == 0]
# print(even_squares)




# nums = [2, 3, 4, 5, 6]
# even_squares = [n ** 2 for n in nums if n % 2 == 0]
# print(even_squares)

# odd_squares = [n ** 2 for n in nums if n % 2 != 0]
# print(odd_squares)


# names = ["Mia", "Alice", "Leo"]
# lengths = {name: len(name) for name in names}
# print(lengths)
# # {'Mia': 3, 'Alice': 5, 'Leo': 3}​


# names = ["Mia", "Alice", "Leo"]
# lengths = {}
# for name in names:
#     lengths[name] = len(name)
# print(lengths)


# scores = [45, 72, 60]
# passing = {
#            score: "Pass"
#            for score in scores
#            if score >= 50
#            }
# print(passing)

# {72: 'Pass', 60: 'Pass'}​


# names = ["Mia", "Leo"]
# scores = [72, 60]
# grades = {name: score for name, score in zip(names, scores)}
# print(grades)

# {'Mia': 72, 'Leo': 60}​

# defaults = {"mode": "live", "retries": 2}
# override = {"mode": "test"}
# config = {**defaults, **override}
# print(config)

# {'mode': 'test', 'retries': 2}​

# first = {"a": 1, "b": 2}
# second = {"e": 3}
# third = {"a": 9}
# # When merging dictionaries, later dictionaries overwrite earlier ones for duplicate keys.
# merged = {**first, **second, **third}
# vowels = {key: value for key, value in merged.items()
#           if key in "aeiou"}

# # {'a': 9, 'e': 3}

# record = ("Mia", "Auckland", 72)
# name, _, score = record
# # print(name, score)
# for _ in range(3):
#     print("Checking the file")


# import random
# numbers = [random.randint(1, 5) 
#            for _ in range(3)]
# print(numbers)



# budget = 1_200_000
# same_budget = 1200000

# print(budget == same_budget)
# # Output: True

# print(f"{budget:,}")
# # Output: 1,200,000



# name, _ = ("Mia", 21)
# for _ in range(3):
#     print(name)
# print(1_000 + 25)

# names = ["Mia", "Leo"]

# for index, name in enumerate(names):
#     print(index, name)

# names = ["Mia", "Leo"]

# for number, name in enumerate(names, start=1):
#     print(f"{number}. {name}")



# names = ["Mia", "Leo"]
# scores = [72, 60]

# print(list(zip(names, scores)))
# # [('Mia', 72), ('Leo', 60)]

# for name, score in zip(names, scores):
#     print(name, score)



# names = ["Mia", "Leo"]
# scores = [72, 60]
# campuses = ["Albany", "Wellington"]

# for name, score, campus in zip(names, scores, campuses):
#     print(name, score, campus)

# Mia 72 Albany
# Leo 60 Wellington


# names = ["Mia", "Leo"]
# scores = [72, 60]
# #print(list(zip(names, scores)))
# print(list(zip(names, scores, strict=True)))


# pairs = [("Mia", 72), ("Leo", 60)]
# names, scores = zip(*pairs)
# print(names)
# # ('Mia', 'Leo')​
# print(scores)
# # (72, 60)​

# names = ["Mia", "Leo", "Ana"]
# #scores = [72, 85]
# scores = [72, 85, 90]
# print(list(zip(names, scores)))

# for number, (name, score) in enumerate(zip(names, scores), start=1):
#     print(f"{number}. {name} {score}")



# scores = [45, 60, 72]
# adjusted = map(lambda n: n + 5, scores)
# print(list(adjusted))
# # [50, 65, 77]​

# passing = filter(lambda n: n >= 60, scores)
# print(list(passing))
# # [60, 72]​


# scores = [72, 45, 60]
# print(sorted(scores))
# # [45, 60, 72]​

# print(sorted(scores, reverse=True))
# # [72, 60, 45]​

# print(scores)
# # [72, 45, 60]​


names = ["Mia", "Alice", "Leo"]
by_length = sorted(names, key=len)
print(by_length)
# ['Mia', 'Leo', 'Alice']​
print(sorted(names))
# ['Alice', 'Leo', 'Mia']​