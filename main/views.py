from django.shortcuts import redirect, render
from main.models import Category, Post, Subscribers
from django.contrib import messages

def home(request):
    categories = Category.objects.all()
    posts = Post.objects.filter(is_featured=True, status=1)
    latest_post = Post.objects.filter(status=1).order_by('-created_at').first()

    return render(request, 'home.html', {'categories': categories, 'posts': posts, 'latest_post': latest_post})

def blog(request, slug):
    post = Post.objects.filter(slug=slug, status=1).first()
    return render(request, 'blog.html', {'post' : post} )

def subscribe(request):
    if request.method == "POST":
        email = request.POST.get('subscriber_email')
        if email:
            Subscribers.objects.create(email=email)
            messages.success(request, "Successfully Subscribed to the Newsletter!")
    return redirect('home')

def category(request, category):
    posts = Post.objects.filter(category__name=category, status=1)
    return render(request, 'home.html', {'posts': posts, 'category': category})