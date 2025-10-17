from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from django.views.decorators.http import require_POST
from django.conf import settings
from django.core.mail import send_mail
from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required

from customers.forms import MessageForm
from customers.models import Customer, Message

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
        message.save()
        subject = f'New Cutomer Message From: {customer.first_name}'
        body = f'''
        The following site message was received from {customer.first_name} at
        {message.created.strftime("%m-%d-%Y")}.

        Subject: "{message.subject}"
        Message: "{message.message}"'''
        send_mail(
            subject,
            body,
            settings.DEFAULT_FROM_EMAIL,
            [settings.CONTACT_EMAIL],
        )
        messages.success(
            request,
            'Thank you for reaching out! Your message has been delivered to Mr. Coffelt\'s inbox, and he shall get back to your shortly!'
        )
        return redirect(reverse('landing:index'))
    else:
        messages.error(
            request,
            f'Sorry! An error ocurred while attempting to submit your message. Plesase try again or contact Mr. Coffelt directly at {settings.CONTACT_EMAIL}'
        )
        return redirect(reverse('customers:contact'))



def contact_me(request):
    form = MessageForm()
    return render(
        request,
        'customers/contact.html',
        {
            'section': 'contact',
            'form': form,
        }
    )


@staff_member_required
def admin_customer_messages(request, customer_id):
    customer = get_object_or_404(Customer, id=customer_id)
    messages = customer.messages.order_by('created')
    return render(
        request,
        'admin/customers/customer/detail.html',
        {
            'customer': customer,
            'messages': messages,
        }
    )