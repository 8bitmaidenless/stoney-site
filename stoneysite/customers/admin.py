from django.contrib import admin

from customers.models import Customer, Message


class MessageInline(admin.StackedInline):
    model = Message


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = [
        'first_name',
        'last_name',
        'email',
        'phone',
        'created',
        'unreplied',
        'category',
    ]
    list_filter = [
        'created',
        'unreplied',
        'city',
        'category',
    ]
    search_fields = [
        'first_name',
        'last_name',
        'email',
        'phone',
        'notes',
    ]
    list_editable = ['unreplied', 'category']
    ordering = ['category', 'first_name']
    inlines = [MessageInline]


@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = [
        'customer',
        'subject',
        'created',
        'replied',
        'spam',
        'notified',
    ]
    list_filter = [
        'customer',
        'created',
        'updated',
        'replied',
        'spam',
        'notified',
    ]
    search_fields = [
        'customer__first_name',
        'subject',
        'content',
    ]
    list_editable = ['spam', 'replied']
    ordering = ['-created']
    