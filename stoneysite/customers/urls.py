from django.urls import path

from customers import views


app_name = 'customers'
urlpatterns = [
    path('message/', views.customer_message, name='message'),
    path('', views.contact_me, name='contact'),
    path(
        'admin/customer/<int:customer_id>/messages/',
        views.admin_customer_messages,
        name='admin_customer_messages'
    ),
]