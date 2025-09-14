from django.contrib import admin
from contactform.models import Contactform


class ContactAdmin(admin.ModelAdmin):
     list_display = ('fullname', 'email', 'message')

     
admin.site.register(Contactform, ContactAdmin)
