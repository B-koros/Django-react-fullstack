from django.shortcuts import render,redirect
from .models import Post
from django.contrib.auth.decorators import login_required
from . import forms


# Create your views here.
def post_list(request):
    posts = Post.objects.all().order_by('-date')#fetching the post  from database and ordering them by date in descending order
    return render(request, 'posts/post_list.html' ,{'posts':posts})
def post_page(request, slug):
    post = Post.objects.get(slug=slug)# get the post with the matching slug from the database
    return render(request, 'posts/post_page.html',{'post':post})
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from . import forms


# This decorator ensures that only logged-in users can access this view.
# If a user is not logged in, they will be redirected to the login page.
@login_required(login_url="users:login")
def post_new(request):

    # Check whether the user has submitted the form.
    # A POST request means the user clicked the "Add Post" button.
    if request.method == "POST":

        # Create a form instance using the submitted form data and uploaded files.
        # request.POST contains text fields (title, body, slug).
        # request.FILES contains uploaded files (banner image).
        form = forms.CreatePost(request.POST, request.FILES)

        # Validate the submitted data.
        # Django checks:
        # - Required fields are filled.
        # - Maximum lengths are not exceeded.
        # - Slug format is correct.
        # - Image upload is valid.
        if form.is_valid():

            # Create a Post object from the form data,
            # but DON'T save it to the database yet.
            # We delay saving because we still need to add the author.
            newpost = form.save(commit=False)

            # Set the author to the currently logged-in user.
            # request.user is automatically provided by Django.
            newpost.author = request.user

            # Now save the completed Post object to the database.
            newpost.save()

            # After saving successfully, redirect the user
            # to the page that lists all posts.
            return redirect("posts:list")

        else:
            # If validation fails, print the errors in the terminal.
            # This is useful for debugging during development.
            print(form.errors)

    else:
        # This block runs when the page is opened normally (GET request).
        # Create an empty form so the user can enter new post details.
        form = forms.CreatePost()

    # Render the template.
    # If this is a GET request, an empty form is displayed.
    # If this is an invalid POST request, the same form (with the user's
    # data and validation errors) is sent back to the template.
    return render(request, "posts/new_post.html", {"form": form})
