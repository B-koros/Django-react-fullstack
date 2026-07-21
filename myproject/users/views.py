from django.shortcuts import render,redirect
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm
from django.contrib.auth import login 

# Create your views here.
def register(request):
    if request.method == "POST":# when a user submits the registration form, the view will handle the form submission and create a new user account.
        form= UserCreationForm(request.POST)#takes all the data entered by the  user
        if form.is_valid():#validates if the data is correct and meeets the requirements for creating a new user account
            login(request,form.save() )#save the new users data in the database or directly log the user in after successful registration
            return redirect("posts:list")
    else:
         form = UserCreationForm() #if its not a new post request just display and empty data
    return render(request, 'users/register.html' ,{"form":form})
from django.contrib.auth import login

def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            return redirect("posts:list")
    else:
        form = AuthenticationForm()

    return render(request, "users/login.html", {"form": form})