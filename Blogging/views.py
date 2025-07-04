from django.shortcuts import render
from blog.models import BlogModel
from post.models import PostModel

def home(request, blog_slug = None):
    blogs = BlogModel.objects.all()
    all_posts = PostModel.objects.all()

    filtered_posts = None

    if blog_slug:
        blog = BlogModel.objects.get(slug = blog_slug)                         #You need to first fetch the BlogModel instance using the slug, then filter the posts using that instance.
        filtered_posts = PostModel.objects.filter(blog = blog)

    return render(request, 'home.html', {
                                             'blog': blogs,
                                             'all_posts': all_posts,
                                             'filtered_posts': filtered_posts,
                                        })
