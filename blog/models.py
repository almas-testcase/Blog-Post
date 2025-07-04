from django.db import models

# Create your models here.
class BlogModel(models.Model):
      blog_name = models.CharField(max_length=20)
      slug = models.SlugField(max_length=30 , unique=True, null=True, blank=True)

      def __str__(self):
            return f'{self.blog_name}'