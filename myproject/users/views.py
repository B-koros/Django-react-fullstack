from django.shortcuts import render,redirect
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm
from django.contrib.auth import login ,logout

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
        form = AuthenticationForm(data=request.POST)#creating a  form  instance wih the data submitted
        if form.is_valid(): #check whether the entered data exist and correct like in the database 
            login(request, form.get_user()) #log the user in by calling the login function and passing the request object and the authenticated user instance
            if 'next' in request.POST:
                return redirect(request.POST.get('next'))
            else:
             return redirect("posts:list") #after successful login, the user is redirected to the post list page using the redirect function and the URL name "posts:list"
    else:
        form = AuthenticationForm() #if the request method is not POST, an empty AuthenticationForm instance is created to display the login form to the user.

    return render(request, "users/login.html", {"form": form})# the login page is rendered if the first  two condictions are not met 
def  logout_view(request):
    if request.method == "POST":# check if the request method is POST, indicating that the user has submitted a logout request.
        logout(request)# log the user out by calling the logout function and passing the request object. This will clear the session data and log the user out of the application.
        return redirect("posts:list") #after logging out, the user is redirected to the post list page using the redirect function and the URL name "posts:list"