from django.db import models


class Service(models.Model):
    service_title = models.CharField(max_length=150)
    service_desc = models.TextField()
    service_read_link = models.CharField(max_length=150)
    service_img = models.FileField(upload_to="media",max_length=250,null = True,default=None)


class Foodsection(models.Model):
    dish_type = models.CharField(max_length=100)

    def __str__(self):
        return self.dish_type
    

class Menu(models.Model):
    dish_name = models.CharField(max_length=60)
    dish_price = models.CharField(max_length=5)
    dish_img = models.FileField(upload_to="media", max_length=250, null=True, default=None)
    dish_desc = models.TextField()
    dish_ref = models.ForeignKey(Foodsection, on_delete=models.CASCADE, related_name='foodie', default=None)

    def __str__(self):
        return self.dish_name
    

class Course(models.Model):
    type = models.CharField(max_length=25)


class MainCourse(models.Model):
    food_name = models.CharField(max_length=60)
    food_price = models.CharField(max_length=5)
    food_img = models.FileField(upload_to="media", max_length=250, null=True, default=None)
    food_desc = models.TextField()
    food_reff = models.ForeignKey(Course, on_delete=models.CASCADE, default=None, null=True, related_name='foodie2')