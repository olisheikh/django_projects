from django.urls import path 
from .views import hello, posts 

urlpatterns = [
    path('hello/', hello, name='greetings'),
    path('method-demo/', posts, name='method-demo'),
    
]