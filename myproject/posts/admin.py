from django.contrib import admin
#import your  post model here 
from .models  import Post

# Register your models here.
admin.site.register(Post)