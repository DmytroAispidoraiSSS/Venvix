from django.contrib import admin
from market.models import Category
from market.models import FlavorTag
from market.models import Product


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