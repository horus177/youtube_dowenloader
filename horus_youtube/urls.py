
from django.urls import path,include
from . import views
app_name='horus_youtube'
urlpatterns = [
    
    path('', views.youtube_home,name='youtube_home' ) ,
]