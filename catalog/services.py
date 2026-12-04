from django.core.cache import cache
from .models import Product

def get_all_products():
    """Возвращает список всех продуктов с низкоуровневым кешированием."""
    cache_key = "all_products_list"
    products = cache.get(cache_key)

    if products is None:
        # Обязательно превращаем QuerySet в list, чтобы данные реально сохранились в Redis
        products = list(Product.objects.all())
        cache.set(cache_key, products, timeout=60 * 15)  # Кешируем на 15 минут

    return products


def get_products_by_category(category_id):
    """Возвращает список продуктов указанной категории с кешированием."""
    cache_key = f"products_category_{category_id}"
    products = cache.get(cache_key)

    if products is None:
        products = list(Product.objects.filter(category_id=category_id))
        cache.set(cache_key, products, timeout=60 * 15)

    return products
