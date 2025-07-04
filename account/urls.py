
from django.urls import path 
from . import views

urlpatterns = [
    path('signup/', views.signup, name = 'signup'),
    path('profile/', views.profile , name = 'profile'),
    # path('login/', views.user_login, name = 'login'),
    path('login/', views.user_login_view.as_view(), name = 'login'),
    path('logout/', views.user_logout , name = 'logout'),


    # path('edit_post/card/<int:id>', views.edit_post , name = 'edit_post'),
    path('edit_post/card/<int:id>', views.edit_post_class_view.as_view() , name = 'edit_post'),
    path('delete_post/card/<int:id>', views.delete_post_class_view.as_view() , name = 'delete_post'),

    path('change_pass/', views.change_pass , name = 'change_pass'),
    path('set_pass/', views.set_pass , name = 'set_pass'),

    path('card/details_post/<int:id>', views.details_view.as_view() , name = 'post_details'),
]
