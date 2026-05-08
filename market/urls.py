from django.urls import path

from market.views import about_page
from market.views import add_to_cart
from market.views import cart_page
from market.views import catalog_page
from market.views import category_page
from market.views import checkout_page
from market.views import home_page
from market.views import order_success_page
from market.views import process_checkout
from market.views import product_page
from market.views import purchase_history_page
from market.views import subscribe_newsletter
from market.views import update_cart_quantity

urlpatterns = [
    path("", home_page, name="home"),
    path("about/", about_page, name="about"),
    path("catalog/", catalog_page, name="catalog"),
    path("category/<int:category_id>/", category_page, name="category"),
    path("product/<int:product_id>/", product_page, name="product"),
    path("cart/", cart_page, name="cart"),
    path("cart/add/<int:product_id>/", add_to_cart, name="add_to_cart"),
    path("cart/update/<int:product_id>/<str:action>/", update_cart_quantity, name="update_cart_quantity"),
    path("checkout/", checkout_page, name="checkout"),
    path("checkout/process/", process_checkout, name="process_checkout"),
    path("order-success/<int:order_id>/", order_success_page, name="order_success"),
    path("purchase-history/", purchase_history_page, name="purchase_history"),
    path("subscribe/", subscribe_newsletter, name="subscribe_newsletter"),
]