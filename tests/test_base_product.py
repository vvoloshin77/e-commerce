import pytest

from src.base_product import BaseProduct


def test_base_product() -> None:
    with pytest.raises(TypeError):
        BaseProduct() #type: ignore[abstract]
