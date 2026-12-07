from src.base_product import BaseProduct
from src.print_mixin import PrintMixin


class Product(BaseProduct, PrintMixin):
    """Класс содержащий информацию о продукте"""

    def __init__(self, name: str, description: str, price: float, quantity: int) -> None:
        self.name = name
        self.description = description
        self.__price = price
        if quantity <= 0:
            raise ValueError("Товар с нулевым количеством не может быть добавлен")
        self.quantity = quantity
        super().__init__()

    def __str__(self) -> str:
        return f"{self.name}, {self.__price:g} руб. Остаток: {self.quantity} шт."

    def __add__(self, other: "Product") -> float:
        if type(other) is type(self):
            return (self.__price * self.quantity) + (other.__price * other.quantity)
        else:
            raise TypeError("Складывать можно только товары одного класса")

    @property
    def price(self) -> float:
        return self.__price

    @price.setter
    def price(self, new_price: float) -> None:
        if new_price <= 0:
            print("Цена не должна быть нулевая или отрицательная")
            return

        if new_price < self.__price:
            message = input("Цена ниже предыдущей. Подтвердить изменения ? y/n: ")
            if message.lower() != "y":
                print("Корректировка цены отменена")
                return
        self.__price = new_price

    @classmethod
    def new_product(cls, prod_dic: dict, products_list: list["Product"]) -> "Product":
        """Класс-метод сравнивающий товары по названию и складывающий остатки вместе, устанавливаю большую цену"""
        for prod in products_list:
            if prod.name == prod_dic["name"]:
                prod.quantity += prod_dic["quantity"]

                if prod_dic["price"] > prod.price:
                    prod.price = prod_dic["price"]
                return prod

        return cls(
            prod_dic["name"],
            prod_dic["description"],
            prod_dic["price"],
            prod_dic["quantity"],
        )


class Category:
    """Класс содержащий информацию о категории"""

    products_count = 0
    category_count = 0

    def __init__(self, name: str, description: str, prod: list[Product]) -> None:
        self.name = name
        self.description = description
        self.__prod = prod
        Category.products_count += len(self.__prod)
        Category.category_count += 1

    def __str__(self) -> str:
        total_quantity = sum(prod.quantity for prod in self.__prod)
        return f"{self.name}, количество продуктов: {total_quantity} шт."

    def add_product(self, prod: Product) -> None:
        if isinstance(prod, Product):
            self.__prod.append(prod)
            Category.products_count += 1
        else:
            raise TypeError("Можно добавлять только объекты Product и его наследников")

    @property
    def products(self) -> str:
        products_str = ""
        for pr in self.__prod:
            products_str += f"{str(pr)}\n"
        return products_str

    @property
    def product_list(self) -> list[Product]:
        return self.__prod

    def average_product_price(self) -> float:
        try:
            return sum([product.price for product in self.__prod]) / len(self.__prod)
        except ZeroDivisionError:
            return 0
