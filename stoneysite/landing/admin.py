from django.contrib import admin

from landing.models import JobPhoto, Service


@admin.register(JobPhoto)
class JobPhotoAdmin(admin.ModelAdmin):
    list_display = [
        'title',
        'image',
        'public',
        'created',
        'updated',
    ]
    list_filter = ['public', 'created', 'updated']
    list_editable = ['public']
    search_fields = ['title', 'caption', 'description']
    ordering = ['created']
    prepopulated_fields = {'slug': ('title',)}


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ['name']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name', 'description']
    