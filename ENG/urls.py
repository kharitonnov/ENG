from django.contrib import admin
from django.urls import path
from words import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('register/', views.user_register, name='register'),
    path('add/', views.add_word, name='add_word'),
    path('my-words/', views.my_words, name='my_words'),
    path('delete/<int:word_id>/', views.delete_word, name='delete_word'),
    path('learn/', views.learn_words, name='learn_words'),
]
