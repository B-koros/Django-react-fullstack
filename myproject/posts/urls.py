from django.urls import path
from . import views
app_name = 'posts'
urlpatterns = [
    path('',views.post_list, name="list"),
    path('newpost',views.post_new, name="newpost"),
    path('<slug:slug>/', views.post_page, name='page'),
    
   ]
