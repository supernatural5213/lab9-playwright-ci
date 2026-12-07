import pytest

# Адрес локального сервера: python -m http.server 8000 --bind 127.0.0.1
DELIVERY_URL = "http://127.0.0.1:8000/delivery.html"


@pytest.fixture
def delivery_page(page):
    """Открывает форму расчёта доставки перед каждым тестом."""
    page.goto(DELIVERY_URL)
    return page
