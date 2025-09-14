from django.db import models
class Wedding(models.Model) :
    name = models.CharField(max_length=100)
def __str__(self):
    return self.name
class WedPics(models.Model) :
    wedd_img = models.FileField(upload_to="media",max_length=250,null=True,default=None)
    wed_ref = models.ForeignKey(Wedding,on_delete=models.CASCADE,related_name='wedd')
def __str__(self):
    return self.wedd_img
