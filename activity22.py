#lists

fruit_basket = []

fruit_basket = ["manga", "orens", "apple", "saging", "ubas", "watermelon"]
print(fruit_basket)

#list functions
fruit_basket.append("kiwi")
fruit_basket.append("chico")
fruit_basket.append("melon")
fruit_basket.append("pineapple")
fruit_basket.append("tsesa")
print(fruit_basket)

fruit_basket.insert(1, "papaya")
print(fruit_basket)

fruit_basket.pop()
fruit_basket.pop()
fruit_basket.pop()
fruit_basket.pop(4)
print(fruit_basket)

fruit_basket.remove("apple")
print(fruit_basket)