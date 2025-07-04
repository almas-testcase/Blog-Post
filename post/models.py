from django.db import models
from blog.models import BlogModel

# Create your models here.
class PostModel(models.Model):
      title = models.CharField(max_length=20)
      content = models.TextField()
      created_at = models.DateTimeField(auto_now=True)
      
      blog = models.ForeignKey(BlogModel , on_delete= models.CASCADE)
      image = models.ImageField(upload_to='uploads/', blank=True, null=True)


      def __str__(self):
            return f'{self.title}'