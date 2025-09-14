
from django.contrib import admin
from ourservice.models import Service
from ourservice.models import Menu, Foodsection, Course
from ourservice.models import MainCourse
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('service_title', 'service_desc', 'service_read_link', 'service_img')
class MenuAdmin(admin.ModelAdmin):
    list_display = ('dish_name', 'dish_price', 'dish_img', 'dish_desc', 'dish_ref')
class MainCourseAdmin(admin.ModelAdmin):
    list_display = ('food_name', 'food_price', 'food_img', 'food_desc', 'food_reff')
class FoodsectionAdmin(admin.ModelAdmin):
    list_display = ('dish_type',)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('type',)

admin.site.register(Service, ServiceAdmin)
admin.site.register(Menu, MenuAdmin)
admin.site.register(Foodsection, FoodsectionAdmin)
admin.site.register(MainCourse, MainCourseAdmin)
admin.site.register(Course, CourseAdmin)

