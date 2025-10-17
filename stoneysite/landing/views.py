from django.shortcuts import render, get_object_or_404
from django.http import HttpResponseServerError
from django.conf import settings

from landing.models import JobPhoto, Service
# from customers.forms import MessageForm


def index_page(request):
    primary_photos = JobPhoto.objects.all()[:3]
    primary_ids = primary_photos.values_list('id', flat=True)
    other_photos = JobPhoto.objects.exclude(id__in=primary_ids)
    hero_text = settings.HERO_TEXT
    return render(
        request,
        'landing/index.html',
        {
            'section': 'index',
            'primary': primary_photos,
            'other': other_photos,
            'hero_text': hero_text,
        }
    )


def about_page(request):
    about_text = settings.ABOUT_TEXT
    services = Service.objects.all()
    return render(
        request,
        'landing/about_us.html',
        {
            'section': 'about',
            'about': about_text,
            'services': services,
        }
    )
