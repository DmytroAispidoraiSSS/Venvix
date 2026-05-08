from django.urls import path

from market.views import about_page
from market.views import catalog_page
from market.views import category_page
from market.views import home_page

urlpatterns = [
    path("", home_page, name="home"),
    path("about/", about_page, name="about"),
    path("catalog/", catalog_page, name="catalog"),
    path("category/<int:category_id>/", category_page, name="category"),
]