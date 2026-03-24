from shop import Shop, Discount

# a) Один екземпляр
store = Shop("TechZone", "Електроніка")
print(store.shop_name)
print(store.store_type)
store.describe_shop()
store.open_shop()

# b) Три різні екземпляри
stores = [
    Shop("BookWorld", "Книги"),
    Shop("FashionHub", "Одяг"),
    Shop("GadgetStore", "Гаджети"),
]
for s in stores:
    s.describe_shop()

# c) number_of_units
store2 = Shop("MegaMart", "Супермаркет")
print(f"\nnumber_of_units: {store2.number_of_units}")
store2.number_of_units = 150
print(f"number_of_units після зміни: {store2.number_of_units}")

# d) set / increment
store2.set_number_of_units(200)
store2.increment_number_of_units(30)

# e) Discount
store_discount = Discount("SaleShop", "Одяг", ["Куртка", "Штани", "Кросівки"])
store_discount.get_discounts_products()

# f) all_store
all_store = Shop("AllStore", "Універсальний")
all_store.describe_shop()