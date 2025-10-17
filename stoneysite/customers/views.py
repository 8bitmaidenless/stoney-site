from django.shortcuts import render, redirect
from django.urls import reverse
from django.views.decorators.http import require_POST
from django.conf import settings
from django.core.mail import send_mail
from django.contrib import messages

from customers.forms import MessageForm
from customers.models import Customer

# Create your views here.


@require_POST
def customer_message(request):
    form = MessageForm(data=request.POST)
    if form.is_valid():
        cd = form.cleaned_data
        message = form.save(commit=False)
        customer, created = Customer.objects.get_or_create(
            email=cd['email'],
            defaults={
                'first_name': message.first_name,
                'last_name': cd['last_name'],
                'phone': cd['phone'],
                'company': cd['company'],
            }
        )
        message.customer = customer
        customer.unreplied = True
        customer.save()
        # message.save()

        try:
            subject = f'New Customer Message: {customer.first_name}'
            message = f'''
            The following site message was received from {customer.first_name} at 
            {message.created.strftime("%m/%d/%Y %H:%M")}.

            Subject: "{message.subject}"
            Message: "{message.message}"'''
            send_mail(
                subject,
                message,
                settings.DEFAULT_FROM_EMAIL,
                [settings.CONTACT_EMAIL]
            )
            message.notified = True
            send_mail(
                'Thank you for reaching out!',
                settings.AUTO_REPLY_MESSAGE,
                [customer.email]
            )
        except:
            pass
        message.save()
        messages.success(
            request,
            'Thank you for reaching out! Your message has been delivered to Mr. Coffelt\'s inbox and he will get to it shortly!'
        )
        return redirect(reverse('landing:index'))
    else:
        messages.error(
            request,
            f'Sorry! An error ocurred while attempting to deliver your message! Please try again or contact Mr. Coffelt directly at {settings.CONTACT_EMAIL}.'
        )
        return redirect(reverse('customers:contact'))
    

def contact_me(request):
    form = MessageForm(data=request.GET)
    return render(
        request,
        'customers/contact.html',
        {
            'section': 'contact',
            'form': form,
        }
    )