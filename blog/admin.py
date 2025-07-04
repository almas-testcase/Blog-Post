from django.contrib import admin
from .models import BlogModel

# Register your models here.
# admin.site.register(BlogModel)

class BlogAdmin(admin.ModelAdmin):
    prepopulated_fields={
                           'slug' : ('blog_name',)
                        }
    list_display = ['blog_name' , 'slug']

admin.site.register(BlogModel,BlogAdmin)
