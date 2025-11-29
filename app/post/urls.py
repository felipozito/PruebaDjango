from django.urls import path
from . import views
urlpatterns = [
    path('',views.home, name='home'),#home
    path('post/<int:pk>/', views.post_detail, name="post_detail"),#post_detail
    path('post/new/', views.post_create,name='post_create'),#post_create
    path('post/<int:pk>/edit/',views.post_edit, name='post_edit'),#post_edit
    path('post/<int:pk>/delete/',views.post_delete, name='post_delete'),#post_delete
    #add_comment
    path('post/<int:pk>/comment/', views.add_comment, name="add_comment"),
    #like_post
    path('post/<int:pk>/like/', views.like_post, name="like_post"),
    #my_post
    path('my-post/',views.my_post, name='my_post'),
    #login
    path('login/',views.custom_login, name='custom_login'),
    #register
    path('register/',views.register, name='register'),
    #logout
    path('login/',views.custom_logout, name='custom_logout'),
    
]
