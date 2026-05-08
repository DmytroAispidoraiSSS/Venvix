from django.shortcuts import render


def home_page(request):
    context = {
        "page_title": "VoltRush Energy",
        "hero_title": "ENERGY FOR YOUR DAY",
        "hero_text": "VoltRush is a modern store with stylish energy drinks, яркими смаками and powerful vibes for everyday charge.",
    }
    return render(request, "market/home.html", context)


def about_page(request):
    context = {
        "page_title": "About VoltRush",
        "about_title": "ABOUT OUR STORE",
        "about_text": "VoltRush is an online market focused on energy drinks. We offer modern flavors, a bright visual style, and a convenient shopping experience.",
    }
    return render(request, "market/about.html", context)


def catalog_page(request):
    context = {
        "page_title": "Catalog",
        "catalog_title": "OUR ENERGY CATALOG",
        "catalog_text": "Here you will later see categories, products, and detailed drink cards from the database.",
    }
    return render(request, "market/catalog.html", context)