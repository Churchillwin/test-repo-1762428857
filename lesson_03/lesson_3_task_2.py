from smartphone import Smartphone

catalog = [
    Smartphone("Apple", "iPhone 13", "+79112223344"),
    Smartphone("Samsung", "Galaxy S21", "+79223334455"),
    Smartphone("Xiaomi", "Redmi Note 10", "+79334445566"),
    Smartphone("Huawei", "P40", "+79445556677"),
    Smartphone("Realme", "GT Neo", "+79556667788"),
]

for phone in catalog:
    print(f"{phone.brand} - {phone.model}. {phone.number}")
