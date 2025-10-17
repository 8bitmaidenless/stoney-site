from django import forms
# from phonenumber_field.formfields import PhoneNumberField

from customers.models import Message


class MessageForm(forms.ModelForm):
    email = forms.EmailField(required=True, help_text='required')
    # phone = PhoneNumberField(region='US', required=False)
    phone = forms.CharField(label='Phone number', required=False, max_length=15)
    last_name = forms.CharField(max_length=80, required=False)
    company = forms.CharField(max_length=100, required=False)
    required_css_class = 'is-info'
    class Meta:
        model = Message
        fields = [
            'subject',
            'message',
            'first_name',
        ]
        help_texts = {
            'email': 'required',
            'first_name': 'required',
            'message': 'required',
        }
    field_order = [
        'email',
        'first_name',
        'last_name',
        'phone',
        'company',
        'subject',
        'message',
    ]
    
    
