from django.contrib.auth import views as auth_views
from django.urls import path
from market.views import logout_page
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
from market.views import profile_page
from market.views import purchase_history_page
from market.views import register_page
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

    path("register/", register_page, name="register"),
    path("profile/", profile_page, name="profile"),

    path("login/", auth_views.LoginView.as_view(template_name="registration/login.html"), name="login"),
    path("logout/", logout_page, name="logout"),

    path(
        "password-change/",
        auth_views.PasswordChangeView.as_view(template_name="registration/password_change_form.html"),
        name="password_change",
    ),
    path(
        "password-change/done/",
        auth_views.PasswordChangeDoneView.as_view(template_name="registration/password_change_done.html"),
        name="password_change_done",
    ),
    path(
        "password-reset/",
        auth_views.PasswordResetView.as_view(template_name="registration/password_reset_form.html"),
        name="password_reset",
    ),
    path(
        "password-reset/done/",
        auth_views.PasswordResetDoneView.as_view(template_name="registration/password_reset_done.html"),
        name="password_reset_done",
    ),
    path(
        "reset/<uidb64>/<token>/",
        auth_views.PasswordResetConfirmView.as_view(template_name="registration/password_reset_confirm.html"),
        name="password_reset_confirm",
    ),
    path(
        "reset/done/",
        auth_views.PasswordResetCompleteView.as_view(template_name="registration/password_reset_complete.html"),
        name="password_reset_complete",
    ),

    path("subscribe/", subscribe_newsletter, name="subscribe_newsletter"),
]