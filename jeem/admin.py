from django.contrib import admin
from jeem.models import jeem

class jeemAdmin(admin.ModelAdmin):
    list_display=('jeem_name','jeem_email','jeem_subject','jeem_message')

admin.site.register(jeem,jeemAdmin)
# Register your models here.
