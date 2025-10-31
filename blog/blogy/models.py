from django.db import models
from django.urls import reverse
from django.contrib.auth.models import User
# from ckeditor.fields import RichTextField
from ckeditor_uploader.fields import RichTextUploadingField
from ckeditor.fields import RichTextField

# from datetime import datetime, date
# from django.utils import timezone


class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('home')


class Post(models.Model):
    title = models.CharField(max_length=255)
    title_tag = models.CharField(max_length=255)
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    text = RichTextUploadingField(blank=True, null=True)
    # text = RichTextField(blank=True, null=True)
    # text = RichTextField(blank=True, null=True)
    image = models.ImageField(null=True, blank=True, upload_to='image/')
    video_url = models.URLField(null=True, blank=True)
    post_date = models.DateTimeField(auto_now_add=True)
    # category = models.ForeignKey(Category, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    num_reads = models.PositiveIntegerField(default=0)
    tag = models.TextField(default="")
    # snippet = models.CharField(max_length=255)
    # likes = models.ManyToManyField(User, related_name='liked_posts') 
    

    def total_likes(self):
        return self.likes.count()
  
    def __str__(self):
        return f"{self.title} | {self.author}"

    def get_absolute_url(self):
        return reverse('home')
       


class ContactForm(models.Model):
    name = models.CharField(max_length=50, null=True)
    email = models.CharField(max_length=50)
    txt = models.TextField()
    subject = models.CharField(max_length=255)  # Add this line to define the subject field
    response = models.TextField(blank=True)
    date = models.DateField(auto_now_add=True, blank=True)

    def __str__(self):
        return self.name