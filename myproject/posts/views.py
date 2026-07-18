from django.shortcuts import render
from .models import Post



# Create your views here.
def post_list(request):
    posts = Post.objects.all().order_by('-date')#fetching the post  from database and ordering them by date in descending order
    return render(request, 'posts/post_list.html' ,{'posts':posts})
def post_page(request, slug):
    post = Post.objects.get(slug=slug)# get the post with the matching slug from the database
    return render(request, 'posts/post_page.html',{'post':post})
    