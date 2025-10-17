from django.urls import path

from customers import views


app_name = 'customers'
urlpatterns = [
    path('message/', views.customer_message, name='message'),
    path('', views.contact_me, name='contact'),
]