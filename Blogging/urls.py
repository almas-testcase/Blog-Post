
from django.contrib import admin
from django.urls import path , include
from . import views
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('blog/', include('blog.urls')),
    path('post/', include('post.urls')),
    path('account/', include('account.urls')),
    path('blog/<slug:blog_slug>/', views.home, name='filtered_blog'),
]

urlpatterns += static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)