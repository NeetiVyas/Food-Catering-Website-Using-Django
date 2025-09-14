from django.contrib import admin
from caters.models import Wedding,WedPics
@admin.register(Wedding)
class WeddAdmin(admin.ModelAdmin) :
    list_display = ('name',)
@admin.register(WedPics)
class PicAdmin(admin.ModelAdmin) :
    list_display = ('wedd_img','wed_ref')
