from django.shortcuts import render
from .models import Post

def blog(request):
    posts = Post.objects.all()
    # Cambiamos "blog/blog.html" por "core/blog.html" si el archivo se quedó en core
    return render(request, "core/blog.html", {'posts': posts})
