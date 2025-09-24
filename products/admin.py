from django.contrib import admin
from .models import Category,Product,File

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ["title", "is_enable", "created_time", "parent", "updated_time"]
    list_filter = ["is_enable", "parent"]
    search_fields = ["title"]

class FileInLine(admin.StackedInline):
    model = File
    extra = 1
    fields = ["title", "file", "is_enable"]

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ["title", "is_enable", "created_time"]
    list_filter = ["title", "created_time"]
    search_fields = ["title"]
    inlines = [FileInLine]
    filter_horizontal = ["categories"]