from django.shortcuts import get_object_or_404
from django.shortcuts import render

from market.models import Category
from market.models import Product


def home_page(request):
    categories = Category.objects.all().order_by("name")
    products = Product.objects.select_related("category").all().order_by("-created_at")[:6]

    context = {
        "page_title": "VoltRush Energy",
        "hero_title": "CHARGE YOUR DAY",
        "hero_text": "VoltRush is a modern energy drink store with premium flavors, stylish design, and products that come directly from the database.",
        "categories": categories,
        "products": products,
    }
    return render(request, "market/home.html", context)


def about_page(request):
    categories = Category.objects.all().order_by("name")

    context = {
        "page_title": "About VoltRush",
        "about_title": "ABOUT OUR STORE",
        "about_text": "VoltRush is an online energy drink market focused on modern design, real product structure, and a convenient shopping experience.",
        "categories": categories,
    }
    return render(request, "market/about.html", context)


def catalog_page(request):
    categories = Category.objects.all().order_by("name")
    products = Product.objects.select_related("category").all().order_by("name")

    context = {
        "page_title": "Catalog",
        "catalog_title": "OUR ENERGY CATALOG",
        "catalog_text": "This page displays products from the database and will later be expanded with category filtering and product details.",
        "categories": categories,
        "products": products,
        "selected_category": None,
    }
    return render(request, "market/catalog.html", context)


def category_page(request, category_id):
    categories = Category.objects.all().order_by("name")
    category = get_object_or_404(Category, id=category_id)
    products = Product.objects.select_related("category").filter(category=category).order_by("name")

    context = {
        "page_title": category.name,
        "catalog_title": f"{category.name} Drinks",
        "catalog_text": f"Products in the {category.name} category.",
        "categories": categories,
        "products": products,
        "selected_category": category,
    }
    return render(request, "market/catalog.html", context)