from django.urls import path
from . import views
urlpatterns=[
    path('', views.home, name='home'),
    path('blog/<slug:slug>/', views.blog, name='blog'),
    path('subcribers/', views.subscribe, name='subscriber'),
    path('category/<str:category>/', views.category, name='category')
]