from django.contrib import admin

from .models import Category, Location, Post

admin.site.empty_value_display = "Не задано"


class CategoryLocationInline(admin.TabularInline):
    model = Post
    extra = 1


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    inlines = (CategoryLocationInline,)
    list_display = ("title",)


@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    inlines = (CategoryLocationInline,)
    list_display = ("name",)


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = (
        "author",
        "title",
        "category",
        "location",
        "pub_date",
        "is_published",
    )
    list_display_links = (
        "author",
        "title",
    )
    list_editable = (
        "category",
        "location",
        "pub_date",
        "is_published",
    )
    list_filter = (
        "author",
        "title",
        "category",
        "location",
        "pub_date",
        "is_published",
    )
    search_fields = (
        "author",
        "title",
        "category",
        "locationpub_date",
    )
    save_as = True
    save_on_top = True
