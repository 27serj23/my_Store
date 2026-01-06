from .models import Product, Category


def get_products_with_category(count=10, in_stock_only=True, category_id=None):
    """
    Получение товаров с категориями
    """
    queryset = Product.objects.select_related('category')

    if in_stock_only:
        queryset = queryset.filter(stock__gt=0)

    if category_id:
        queryset = queryset.filter(category_id=category_id)

    return queryset[:count] if count else queryset


def get_product_by_id(product_id):
    """
    Получение товара по ID
    """
    try:
        return Product.objects.select_related('category').get(id=product_id)
    except Product.DoesNotExist:
        return None


def get_categories(count=10):
    """
    Получение категорий
    """
    return Category.objects.all()[:count] if count else Category.objects.all()
