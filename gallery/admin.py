from django.contrib import admin

# Register your models here.
from .models import Product
# from .models import CustomUser
# Uncomment the line below if you have a custom user model
# Ensure you have the correct import for your custom user 
from .models import CustomUser

admin.site.register(CustomUser)  





admin.site.register(Product)