from django.db import models

class Standard(models.Model):
    category = models.CharField(max_length=100)

    def __str__(self):
        return self.category
    

class Article(models.Model):   # Creating a model
    name = models.CharField(max_length=25)   # fields
    desc = models.CharField(max_length=300)
    article_type = models.ForeignKey(Standard,on_delete=models.CASCADE)
    image = models.ImageField(upload_to='article_images',null=True,blank=True)
    video = models.FileField(upload_to='article_videos',null=True,blank = True)

    is_deleted = models.BooleanField(default=False)
    deleted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    




    
    
    #delete()


# 3 ways  to perform CRUD

# Admin Panel
# Shell   --- get interactive console
# Django views





