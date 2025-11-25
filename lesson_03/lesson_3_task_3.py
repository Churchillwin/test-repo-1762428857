from address import Address
from mailing import Mailing
from_address = Address(
    "400005",
    "Волгоград",
    "Ленина",
    "10",
    "25"
)
to_address = Address(
    "101000",
    "Москва",
    "Тверская",
    "15",
    "8"
)
mailing = Mailing(
    to_address=to_address,
    from_address=from_address,
    cost=350,
    track="RA123456789RU"
)
print(
    f"Отправление {mailing.track} из "
    f"{mailing.from_address.index}, {mailing.from_address.city}, "
    f"{mailing.from_address.street}, {mailing.from_address.house} - "
    f"{mailing.from_address.apartment} в "
    f"{mailing.to_address.index}, {mailing.to_address.city}, "
    f"{mailing.to_address.street}, {mailing.to_address.house} - "
    f"{mailing.to_address.apartment}. "
    f"Стоимость {mailing.cost} рублей."
)
