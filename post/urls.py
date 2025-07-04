
from django.urls import path 
from . import views

urlpatterns = [
    # path('', views.post, name = 'post'),
      path('', views.postclassview.as_view(), name = 'post'),
]


