import math
from django.db import models
from django.contrib.auth.models import User


# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Categories"
    def __str__(self):
        return self.name
    
StatusChoices = (
    (0,'Draft'),
    (1, 'Published')
)
    
class Post(models.Model):
    title = models.CharField()
    short_description = models.CharField(max_length=500)
    content = models.TextField(max_length=2000)
    category = models.ManyToManyField(Category, blank=True)
    slug= models.SlugField(unique=True, blank=True)
    featured_image = models.ImageField(upload_to='blogs/%Y/%m/%d', blank=True, null=True)
    status = models.BooleanField(choices=StatusChoices, default=0)
    is_featured = models.BooleanField(default=False)
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    @property
    def read_time(self):
        # 1. Count the words in your post content
        word_count = len(self.content.split())
        
        # 2. Divide by average reading speed (200 words per minute)
        # math.ceil rounds up, so 1.2 minutes becomes a 2 minute read
        minutes = math.ceil(word_count / 200)
        
        # 3. Return a fallback of 1 minute if the post is incredibly short
        return minutes if minutes > 0 else 1
    
class Subscribers(models.Model):
    email = models.EmailField(unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)