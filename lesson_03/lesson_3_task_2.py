from smartphone import Smartphone

catalog = []

catalog.append(Smartphone("Apple", "iPhone 14", "+79000000001"))
catalog.append(Smartphone("Samsung", "Galaxy S22", "+79000000002"))
catalog.append(Smartphone("Xiaomi", "Mi 12", "+79000000003"))
catalog.append(Smartphone("Google", "Pixel 7", "+79000000004"))
catalog.append(Smartphone("Huawei", "P50", "+79000000005"))

for phone in catalog:
    print(f"{phone.brand} - {phone.model}. {phone.number}")
