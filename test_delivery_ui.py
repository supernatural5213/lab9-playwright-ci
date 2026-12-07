import pytest
from playwright.sync_api import expect


def calculate(page, amount, zone):
    page.get_by_test_id("amount").fill(amount)
    page.get_by_test_id("zone").select_option(zone)
    page.get_by_test_id("calc").click()


# TC-01..TC-09: корректный ввод, проверяются стоимость доставки и итог
@pytest.mark.parametrize(
    "amount, zone, fee, total",
    [
        ("5000", "city", "1000", "6000"),      # TC-01 обычный заказ, город
        ("5000", "region", "2000", "7000"),    # TC-02 обычный заказ, область
        ("0", "city", "1000", "1000"),         # TC-03 нижняя граница суммы
        ("9999", "city", "1000", "10999"),     # TC-04 ниже границы, город
        ("9999", "region", "2000", "11999"),   # TC-05 ниже границы, область
        ("10000", "city", "0", "10000"),       # TC-06 граница, город
        ("10000", "region", "0", "10000"),     # TC-07 граница, область
        ("10001", "city", "0", "10001"),       # TC-08 выше границы, город
        ("15000", "region", "0", "15000"),     # TC-09 выше границы, область
    ],
    ids=[
        "TC01-city-5000", "TC02-region-5000", "TC03-city-0",
        "TC04-city-9999", "TC05-region-9999", "TC06-city-10000",
        "TC07-region-10000", "TC08-city-10001", "TC09-region-15000",
    ],
)
def test_delivery_fee(delivery_page, amount, zone, fee, total):
    calculate(delivery_page, amount, zone)
    expect(delivery_page.get_by_test_id("result")).to_be_visible()
    expect(delivery_page.get_by_test_id("fee")).to_have_text(fee)
    expect(delivery_page.get_by_test_id("total")).to_have_text(total)


# TC-10..TC-12: некорректный ввод, ожидается сообщение об ошибке
@pytest.mark.parametrize(
    "amount",
    ["", "-1", "abc"],
    ids=["TC10-empty", "TC11-negative", "TC12-letters"],
)
def test_invalid_amount(delivery_page, amount):
    calculate(delivery_page, amount, "city")
    expect(delivery_page.get_by_test_id("error")).to_be_visible()
    expect(delivery_page.get_by_test_id("result")).to_be_hidden()
