# ===========tuple================
point = (10, 20)
print(point)
print(type(point))
single = (10,)
print(single)
print(type(single))
another_tuple = 1, 2, 3
print(another_tuple)
print(type(another_tuple))
print(type(10))

print(point[0])
print(point[-1])
print(len(point))

# point[1]= 2 нельзя, т.к. tuple неизменяемый
x, y = point
print(f"x = {x}, y = {y}")


def min_max(values):
    return min(values), max(values)


low, high = min_max([6, 10, 0, 79])
print(f"min = {low}, max = {high}")

# ============dict=====================
person = {
    "name": "Sveta",
    "age": 22,
    "city": "Limassol"
}
empty_dict = {}

print(person)
print(len(person))
print(person["name"])
print(person["age"])
print(person["city"])

person["email"] = "sveta@gmail.com"
print(person)
# print(person["family"])

print(person.get("family"))
print(person.get("family", "key not found"))

person["email"] = "sveta!@gmail.com"
print(person)

del person["email"]
print(person)

print("name" in person)
print("email" in person)

dict_any_types = {
    1: "Sveta",
    "two": 2,
    (0, 1): "efgtyu",
}

dict_any_types[(True, False)] = True
print(dict_any_types)
dict_any_types[(False, True)] = False
print(dict_any_types)

prices = {"milk": 3, "bread": 4, "eggs": 5}
for product in prices:
    print("product: ", product)

for product, price in prices.items():
    print(f"product: {product}, price: {price}$")

print(list(prices.keys()))
print(list(prices.values()))
print(list(prices.items()))
print(sum(prices.values()))

# ================set=================
colors = {"red", "green", "blue", "green", "yellow"}
print(colors)
print(type(colors))
empty_set = set()
empty_dict = {}
print(type(empty_set))
print(type(empty_dict))

names = ["Sveta", "Masha", "Sveta", "Dima", "Sveta"]
print(names)
unique_names = set(names)
print(unique_names)

colors.add("black")
print(colors)

colors.discard("black")
print(colors)
colors.discard("black")
print(colors)
print("black" in colors)
print("red" in colors)

a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
print(a & b)  # пересечение {3,4}
print(a - b)  # разность {1,2}
print(b - a)  # разность {5,6}
print(a | b)  # объединение {1,2,3,4,5,6}

english_len = {"Anna", "Zanna", "John", "Joey"}
german_len = {"Zanna", "John", "Denis"}
print("Знают два языка: ", english_len & german_len)
print("Знают хотя бы один язык: ", english_len | german_len)


raw_numbers = [9,0,7,3,0,5,7,2,8,]
unique_numbers = sorted(set(raw_numbers))
print(unique_numbers)

#   Создайте список из 5 любимых блюд.
#   а) выведите первое и последнее блюдо;
#   б) добавьте ещё одно блюдо в конец;
#   в) отсортируйте список по алфавиту и выведите его.

dishes = ["soup", "cake", "rise", "borsh", "bagel"]
print(dishes)
print(f"First food: {dishes[0]}, Last food: {dishes[-1]}")
dishes.append("Pasta")
print(sorted(dishes))