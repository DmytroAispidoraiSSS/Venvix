from django.contrib import admin

from market.models import Category
from market.models import FlavorTag
from market.models import Order
from market.models import OrderItem
from market.models import Product
from market.models import Review
from market.models import Subscriber


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "created_at", "updated_at")
    search_fields = ("name",)
    readonly_fields = ("created_at", "updated_at")


@admin.register(FlavorTag)
class FlavorTagAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "created_at", "updated_at")
    search_fields = ("name",)
    readonly_fields = ("created_at", "updated_at")


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "category", "price", "created_at", "updated_at")
    list_filter = ("category", "flavor_tags")
    search_fields = ("name", "description")
    readonly_fields = ("created_at", "updated_at")


@admin.register(Subscriber)
class SubscriberAdmin(admin.ModelAdmin):
    list_display = ("id", "email", "created_at")
    search_fields = ("email",)
    readonly_fields = ("created_at",)


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ("product", "product_name", "unit_price", "quantity")


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "full_name", "delivery_method", "total_price", "created_at")
    readonly_fields = ("created_at",)
    inlines = [OrderItemInline]


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ("id", "product", "author_name", "rating", "created_at")
    search_fields = ("product__name", "author_name", "text")
    readonly_fields = ("created_at",)