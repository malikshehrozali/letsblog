from django.contrib import admin
from .models import Category, Post, Subscribers

# Register your models here.
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id','name')

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('id','title','author','status','is_featured')
    list_filter = ('category','author')
    search_fields = ('title','content')
    prepopulated_fields = {"slug": ("title",)}
    list_editable = ('is_featured',)

@admin.register(Subscribers)
class SubscribersAdmin(admin.ModelAdmin):
    list_display = ('id','email')
    search_fields = ('email',)