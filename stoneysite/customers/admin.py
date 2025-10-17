import datetime
import csv

from django.contrib import admin
from django.http import HttpResponse
from django.utils.safestring import mark_safe
from django.urls import reverse

from customers.models import Customer, Message


class MessageInline(admin.StackedInline):
    model = Message


def export_to_csv(modeladmin, request, queryset):
    opts = modeladmin.modal._meta
    content_disposition = f'attachment; filename={opts.verbose_name}.csv'
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = content_disposition
    writer = csv.writer(response)
    fields = [
        field 
        for field in opts.get_fields()
        if not field.many_to_many
        and not field.one_to_many
    ]
    writer.writerow([field.verbose_name for field in fields])
    for obj in queryset:
        data_row = []
        for field in fields:
            value = getattr(obj, field.name)
            if isinstance(value, datetime.datetime):
                value = value.strftime('%m/%d/%Y')
            data_row.append(value)
        writer.writerow(data_row)
    return response
export_to_csv.short_description = 'Export to CSV'


def customer_messages(obj):
    url = reverse('customers:admin_customer_messages', args=[obj.id])
    return mark_safe(f'<a href="{url}">Messages</a>')


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = [
        'first_name',
        'last_name',
        'email',
        'phone',
        customer_messages,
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
    actions = [export_to_csv]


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
    