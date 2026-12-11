import pytest

from src.cat_iterator import CategoryIterator
from src.lawngrass import LawnGrass
from src.product_category import Category, Product
from src.smartphone import Smartphone


def test_product_init(products_smart: Product) -> None:
    assert products_smart.name == "Смартфоны"
    assert (
        products_smart.description
        == "Смартфоны, как средство не только коммуникации, но и получение дополнительных функций для удобства жизни"
    )
    assert products_smart.price == 180000.0
    assert products_smart.quantity == 5


def test_price_setter_negative(capsys: pytest.CaptureFixture[str]) -> None:
    pr = Product(
        "Смартфоны",
        "Смартфоны, как средство не только коммуникации, но и получение дополнительных функций для удобства жизни",
        210000.0,
        6,
    )
    # capsys.readouterr()
    pr.price = -180000.0
    message = capsys.readouterr()
    assert message.out.strip().split("\n")[-1] == "Цена не должна быть нулевая или отрицательная"
    assert pr.price == 210000.0


def test_price_decrease_cancel(monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    pr = Product(
        "Смартфоны",
        "Смартфоны, как средство не только коммуникации, но и получение дополнительных функций для удобства жизни",
        210000.0,
        5,
    )
    # capsys.readouterr()
    monkeypatch.setattr("builtins.input", lambda _: "n")
    pr.price = 180000.0
    message = capsys.readouterr()
    assert message.out.strip().split("\n")[-1] == "Корректировка цены отменена"
    assert pr.price == 210000.0


def test_price_decrease_accept(monkeypatch: pytest.MonkeyPatch) -> None:
    pr = Product(
        "Смартфоны",
        "Смартфоны, как средство не только коммуникации, но и получение дополнительных функций для удобства жизни",
        180000.0,
        5,
    )
    monkeypatch.setattr("builtins.input", lambda _: "y")
    pr.price = 100
    assert pr.price == 100


def test_new_product_existing() -> None:
    products_list = [
        Product(
            "Смартфоны",
            "Смартфоны, как средство не только коммуникации, но и получение дополнительных функций для удобства жизни",
            180000.0,
            5,
        )
    ]
    new_data = {
        "name": "Смартфоны",
        "description": "Смартфоны, как средство не только коммуникации, но и получение дополнительных функций для удобства жизни",
        "price": 180000.0,
        "quantity": 5,
    }
    product = Product.new_product(new_data, products_list)
    assert product.name == "Смартфоны"
    assert (
        product.description
        == "Смартфоны, как средство не только коммуникации, но и получение дополнительных функций для удобства жизни"
    )
    assert product.price == 180000.0
    assert product.quantity == 10
    assert len(products_list) == 1


def test_category_init(categories_smart: Category) -> None:
    assert categories_smart.name == "Iphone 15"
    assert categories_smart.description == "512GB, Gray space"
    assert categories_smart.products == ""


def test_add_product(categories_smart: Category, products_smart: Product) -> None:
    assert Category.products_count == 0
    categories_smart.add_product(products_smart)
    assert Category.products_count == 1
    assert "Смартфоны" in categories_smart.products
    assert "180000 руб." in categories_smart.products
    assert "Остаток: 5 шт." in categories_smart.products


def test_category_counters() -> None:
    Category("A", "B", [])
    Category("B", "D", [])
    assert Category.category_count == 2


def test_new_product_creates_new() -> None:
    p_list = [
        Product(
            "Смартфоны",
            "Смартфоны, как средство не только коммуникации, но и получение дополнительных функций для удобства жизни",
            180000.0,
            5,
        )
    ]
    new_dict = {
        "name": "Ноутбуки",
        "description": "Ноутбуки, как средство не только работы, но и получение дополнительных функций для удобства жизни",
        "price": 210000.0,
        "quantity": 9,
    }
    product = Product.new_product(new_dict, p_list)
    assert product.name == "Ноутбуки"
    assert (
        product.description
        == "Ноутбуки, как средство не только работы, но и получение дополнительных функций для удобства жизни"
    )
    assert product.price == 210000.0
    assert product.quantity == 9
    assert len(p_list) == 1
    assert product is not p_list[0]


def test_new_product_higher_price() -> None:
    pr_list = [
        Product(
            "Смартфоны",
            "Смартфоны, как средство не только коммуникации, но и получение дополнительных функций для удобства жизни",
            180000.0,
            5,
        )
    ]
    new_d = {
        "name": "Смартфоны",
        "description": "Смартфоны, как средство не только коммуникации, но и получение дополнительных функций для удобства жизни",
        "price": 210000.0,
        "quantity": 15,
    }
    product = Product.new_product(new_d, pr_list)
    assert product.name == "Смартфоны"
    assert (
        product.description
        == "Смартфоны, как средство не только коммуникации, но и получение дополнительных функций для удобства жизни"
    )
    assert product.price == 210000.0
    assert product.quantity == 20
    assert len(pr_list) == 1
    assert product is pr_list[0]


def test_product_add() -> None:
    pr_1 = Product("Pineapple", "dzaan gemrieli", 60.60, 800)
    pr_2 = Product("Kombosto", "sashineli", 9.90, 4)
    assert (pr_1 + pr_2) == 48519.6


def test_product_str(products_smart: Product) -> None:
    exp = "Смартфоны, 180000 руб. Остаток: 5 шт."
    assert str(products_smart) == exp


def test_category_str(categories_smart: Category, products_smart: Product) -> None:
    categories_smart.add_product(products_smart)
    exp = "Iphone 15, количество продуктов: 5 шт."
    assert str(categories_smart) == exp


def test_category_iterator(categories_smart: Category, products_smart: Product) -> None:
    categories_smart.add_product(products_smart)
    iterator = CategoryIterator(categories_smart)
    assert iter(iterator) == iterator
    assert next(iterator) == products_smart
    with pytest.raises(StopIteration):
        next(iterator)


def test_add_different_classes(smartphone: Smartphone, lawn_grass: LawnGrass) -> None:
    with pytest.raises(TypeError, match="только товары одного класса"):
        smartphone + lawn_grass


def test_add_product_wrong_type(categories_smart: Category) -> None:
    with pytest.raises(TypeError, match="только объекты Product и его наследников"):
        categories_smart.add_product("строка")  # type: ignore[arg-type]
    assert Category.products_count == 0


def test_add_smartphone(smartphone: Smartphone, categories_smart: Category) -> None:
    assert Category.products_count == 0
    categories_smart.add_product(smartphone)
    assert Category.products_count == 1
    assert "iphone" in categories_smart.products
    assert "900 руб." in categories_smart.products
    assert "Остаток: 4 шт." in categories_smart.products
    # assert smartphone.name in categories_smart.products


def test_add_smartphone_and_product(smartphone: Smartphone, products_smart: Product) -> None:
    with pytest.raises(TypeError, match="только товары одного класса"):
        smartphone + products_smart


def test_add_smartphone_and_smartphone(smartphone: Smartphone) -> None:
    sm = Smartphone("Смартфоны", "Супер", 50505, 990, "vg", "iphone", "256GB", "sky")
    assert smartphone + sm == 900 * 4 + 50505 * 990


def test_product_zero_quantity() -> None:
    with pytest.raises(ValueError):
        Product("Пхипхифон", "fififa", 50.05, 0)


def test_empty_category() -> None:
    category_1 = Category("Mjbebfej", "ndndnndndn", [])
    assert category_1.average_product_price() == 0


def test_average_product_price(smartphone: Smartphone) -> None:
    category_ = Category("Pol", "Pol", [smartphone])
    assert category_.average_product_price() == pytest.approx(900)
