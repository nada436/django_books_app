from django.contrib import admin
from .models import Book, Category, ISBN


class ISBNInline(admin.StackedInline):
    model = ISBN
    extra = 0
    max_num = 1


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'user', 'get_categories', 'get_isbn')
    list_filter = ('user', 'categories')
    search_fields = ('title', 'user__username', 'isbn__isbn_number')
    inlines = [ISBNInline]

    def get_categories(self, obj):
        return ", ".join(category.name for category in obj.categories.all())
    get_categories.short_description = 'Categories'

    def get_isbn(self, obj):
        if hasattr(obj, 'isbn'):
            return obj.isbn.isbn_number
        return "-"
    get_isbn.short_description = 'ISBN'


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')


@admin.register(ISBN)
class ISBNAdmin(admin.ModelAdmin):
    list_display = ('id', 'isbn_number', 'book')