from decimal import Decimal

from django.shortcuts import get_object_or_404
from django.shortcuts import redirect
from django.shortcuts import render

from market.models import Category
from market.models import Order
from market.models import OrderItem
from market.models import Product
from market.models import Review
from market.models import Subscriber


def get_cart(request):
    return request.session.get("cart", {})


def save_cart(request, cart):
    request.session["cart"] = cart
    request.session.modified = True


def get_cart_count(request):
    return sum(get_cart(request).values())


def get_cart_items_with_totals(cart):
    product_ids = [int(product_id) for product_id in cart.keys()]
    products = Product.objects.filter(id__in=product_ids).select_related("category")

    items = []
    total_price = Decimal("0.00")

    for product in products:
        quantity = cart.get(str(product.id), 0)
        item_total = product.price * quantity
        total_price += item_total

        items.append({
            "product": product,
            "quantity": quantity,
            "item_total": item_total,
        })

    return items, total_price


def get_base_context(request):
    return {
        "categories": Category.objects.all().order_by("name"),
        "cart_count": get_cart_count(request),
        "newsletter_message": request.session.pop("newsletter_message", None),
    }


def home_page(request):
    context = get_base_context(request)
    context.update({
        "page_title": "VoltRush Energy",
        "hero_title": "CHARGE YOUR DAY",
        "hero_text": "VoltRush is a modern energy drink store with premium flavors, stylish design, and products that come directly from the database.",
        "products": Product.objects.select_related("category").all().order_by("-created_at")[:6],
        "selected_category": None,
    })
    return render(request, "market/home.html", context)


def about_page(request):
    context = get_base_context(request)
    context.update({
        "page_title": "About VoltRush",
        "about_title": "ABOUT OUR STORE",
        "about_text": "VoltRush is an online energy drink market focused on modern design, real product structure, and a convenient shopping experience.",
        "selected_category": None,
    })
    return render(request, "market/about.html", context)


def catalog_page(request):
    context = get_base_context(request)
    context.update({
        "page_title": "Catalog",
        "catalog_title": "OUR ENERGY CATALOG",
        "catalog_text": "This page displays products from the database and allows navigation by category.",
        "products": Product.objects.select_related("category").all().order_by("name"),
        "selected_category": None,
    })
    return render(request, "market/catalog.html", context)


def category_page(request, category_id):
    category = get_object_or_404(Category, id=category_id)

    context = get_base_context(request)
    context.update({
        "page_title": category.name,
        "catalog_title": f"{category.name} Drinks",
        "catalog_text": f"Only products from the {category.name} category are displayed here.",
        "products": Product.objects.select_related("category").filter(category=category).order_by("name"),
        "selected_category": category,
    })
    return render(request, "market/category.html", context)


def product_page(request, product_id):
    product = get_object_or_404(
        Product.objects.select_related("category").prefetch_related("flavor_tags"),
        id=product_id,
    )

    related_products = Product.objects.select_related("category").filter(
        category=product.category
    ).exclude(
        id=product.id
    ).order_by("name")[:3]

    purchased_product_ids = request.session.get("purchased_product_ids", [])
    reviewed_products = request.session.get("reviewed_products", [])

    has_purchased_product = product.id in purchased_product_ids
    has_already_reviewed = product.id in reviewed_products
    can_review = has_purchased_product and not has_already_reviewed

    if request.method == "POST":
        author_name = request.POST.get("author_name", "").strip()
        review_text = request.POST.get("text", "").strip()
        rating_value = request.POST.get("rating", "").strip()

        if can_review and author_name and rating_value.isdigit():
            rating_number = int(rating_value)

            if 1 <= rating_number <= 5:
                Review.objects.create(
                    product=product,
                    author_name=author_name,
                    text=review_text,
                    rating=rating_number,
                )

                if product.id not in reviewed_products:
                    reviewed_products.append(product.id)

                request.session["reviewed_products"] = reviewed_products
                request.session.modified = True

                return redirect("product", product_id=product.id)

    context = get_base_context(request)
    context.update({
        "page_title": product.name,
        "product": product,
        "selected_category": product.category,
        "related_products": related_products,
        "reviews": product.reviews.all().order_by("-created_at"),
        "average_rating": product.average_rating(),
        "can_review": can_review,
        "has_purchased_product": has_purchased_product,
        "has_already_reviewed": has_already_reviewed,
    })
    return render(request, "market/product.html", context)


def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    cart = get_cart(request)
    product_key = str(product.id)

    if product_key in cart:
        cart[product_key] += 1
    else:
        cart[product_key] = 1

    save_cart(request, cart)
    return redirect("cart")


def cart_page(request):
    cart = get_cart(request)
    items, total_price = get_cart_items_with_totals(cart)

    context = get_base_context(request)
    context.update({
        "page_title": "Cart",
        "selected_category": None,
        "cart_items": items,
        "cart_total": total_price,
    })
    return render(request, "market/cart.html", context)


def update_cart_quantity(request, product_id, action):
    cart = get_cart(request)
    product_key = str(product_id)

    if product_key in cart:
        if action == "increase":
            cart[product_key] += 1
        elif action == "decrease":
            cart[product_key] -= 1
            if cart[product_key] <= 0:
                cart.pop(product_key)

    save_cart(request, cart)
    return redirect("cart")


def checkout_page(request):
    cart = get_cart(request)
    items, total_price = get_cart_items_with_totals(cart)

    context = get_base_context(request)
    context.update({
        "page_title": "Checkout",
        "selected_category": None,
        "cart_items": items,
        "cart_total": total_price,
    })
    return render(request, "market/checkout.html", context)


def process_checkout(request):
    if request.method != "POST":
        return redirect("checkout")

    cart = get_cart(request)
    items, total_price = get_cart_items_with_totals(cart)

    if not items:
        return redirect("cart")

    full_name = request.POST.get("full_name", "").strip()
    delivery_method = request.POST.get("delivery_method", "").strip()
    delivery_city = request.POST.get("delivery_city", "").strip()
    delivery_address = request.POST.get("delivery_address", "").strip()
    pickup_store = request.POST.get("pickup_store", "").strip()
    card_number = request.POST.get("card_number", "").strip().replace(" ", "")
    expiry_date = request.POST.get("expiry_date", "").strip()
    cvv = request.POST.get("cvv", "").strip()

    errors = {}

    if not full_name:
        errors["full_name"] = "Enter your full name."

    if delivery_method not in ["delivery", "pickup"]:
        errors["delivery_method"] = "Choose a delivery method."

    if delivery_method == "delivery":
        if not delivery_city:
            errors["delivery_city"] = "Enter delivery city."
        if not delivery_address:
            errors["delivery_address"] = "Enter delivery address."

    if delivery_method == "pickup":
        if not pickup_store:
            errors["pickup_store"] = "Choose a pickup store."
    if not card_number.isdigit() or len(card_number) != 16:
        errors["card_number"] = "Card number must contain exactly 16 digits."

    if len(expiry_date) != 5 or expiry_date[2] != "/":
        errors["expiry_date"] = "Expiry date must be in MM/YY format."

    if not cvv.isdigit() or len(cvv) not in (3, 4):
        errors["cvv"] = "CVV must contain 3 or 4 digits."

    if errors:
        context = get_base_context(request)
        context.update({
            "page_title": "Checkout",
            "selected_category": None,
            "cart_items": items,
            "cart_total": total_price,
            "form_errors": errors,
            "form_values": {
                "full_name": full_name,
                "card_number": request.POST.get("card_number", ""),
                "expiry_date": expiry_date,
                "cvv": cvv,
                "delivery_method": delivery_method,
                "delivery_city": delivery_city,
                "delivery_address": delivery_address,
                "pickup_store": pickup_store,
            },
        })
        return render(request, "market/checkout.html", context)

    order = Order.objects.create(
        full_name=full_name,
        total_price=total_price,
        delivery_method=delivery_method,
        delivery_city=delivery_city,
        delivery_address=delivery_address,
        pickup_store=pickup_store,
    )

    purchased_product_ids = request.session.get("purchased_product_ids", [])
    paid_order_ids = request.session.get("paid_order_ids", [])

    for item in items:
        OrderItem.objects.create(
            order=order,
            product=item["product"],
            product_name=item["product"].name,
            unit_price=item["product"].price,
            quantity=item["quantity"],
        )

        if item["product"].id not in purchased_product_ids:
            purchased_product_ids.append(item["product"].id)

    paid_order_ids.append(order.id)

    request.session["purchased_product_ids"] = purchased_product_ids
    request.session["paid_order_ids"] = paid_order_ids
    request.session["cart"] = {}
    request.session.modified = True

    return redirect("order_success", order_id=order.id)


def order_success_page(request, order_id):
    order = get_object_or_404(Order.objects.prefetch_related("items__product"), id=order_id)

    context = get_base_context(request)
    context.update({
        "page_title": "Order Success",
        "selected_category": None,
        "order": order,
    })
    return render(request, "market/order_success.html", context)


def purchase_history_page(request):
    paid_order_ids = request.session.get("paid_order_ids", [])
    orders = Order.objects.filter(id__in=paid_order_ids).prefetch_related("items__product").order_by("-created_at")

    context = get_base_context(request)
    context.update({
        "page_title": "Purchase History",
        "selected_category": None,
        "orders": orders,
    })
    return render(request, "market/purchase_history.html", context)


def subscribe_newsletter(request):
    if request.method == "POST":
        email = request.POST.get("email", "").strip()

        if email:
            Subscriber.objects.get_or_create(email=email)
            request.session["newsletter_message"] = "You have successfully subscribed."
        else:
            request.session["newsletter_message"] = "Please enter a valid email."

        request.session.modified = True

    return redirect(request.META.get("HTTP_REFERER", "home"))