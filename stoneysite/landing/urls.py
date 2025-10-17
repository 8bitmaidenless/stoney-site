from django.urls import path

from landing import views


app_name = 'landing'
urlpatterns = [
    path('', views.index_page, name='index'),
    path('about-us/', views.about_page, name='about'),
]