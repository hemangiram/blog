from django.contrib import admin
from account.models import user

class CustomUserAdmin(admin.ModelAdmin):    
    model = user
    list_display = ('first_name', 'last_name', 'username', 'email', 'is_staff', 'is_active')

admin.site.register(user, CustomUserAdmin)  
    
  