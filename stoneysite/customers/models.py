from django.db import models


class Customer(models.Model):
    class CustomerCategory(models.TextChoices):
        LEAD = 'LD', 'Lead'
        OPEN_DEAL = 'OD', 'Open Deal'
        CLOSED_WON = 'CW', 'Closed Won'
        CLOSED_LOST = 'CL', 'Closed Lost'
        SPAM = 'SP', 'Spam'
        COLD = 'CD', 'Cold Lead'
    email = models.EmailField(unique=True)
    first_name = models.CharField(max_length=80)
    last_name = models.CharField(max_length=80, blank=True)
    company = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )
    phone = models.CharField(max_length=10, blank=True)
    country_code = models.CharField(max_length=4, default='+1')
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    unreplied = models.BooleanField(default=True)
    address = models.CharField(max_length=255, blank=True, null=True)
    city = models.CharField(max_length=100, blank=True, null=True)
    state = models.CharField(max_length=2, default='TX', blank=True, null=True)
    postal_code = models.CharField(max_length=20, blank=True, null=True)
    category = models.CharField(
        max_length=2,
        choices=CustomerCategory.choices,
        default=CustomerCategory.LEAD
    )
    notes = models.TextField(blank=True, null=True)
    class Meta:
        ordering = ['-updated']
        indexes = [
            models.Index(fields=['-updated']),
            models.Index(fields=['email']),
            models.Index(fields=['first_name', 'last_name']),
        ]
    
    def __str__(self):
        return f'{self.first_name} {self.last_name}: {self.email}'
    

class Message(models.Model):
    customer = models.ForeignKey(
        Customer,
        related_name='messages',
        on_delete=models.CASCADE
    )
    subject = models.CharField(max_length=100, blank=True, null=True)
    message = models.TextField()
    first_name = models.CharField(max_length=80)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    replied = models.BooleanField(default=False)
    spam = models.BooleanField(default=False)
    notified = models.BooleanField(default=False)
    class Meta:
        ordering = ['-created']
        indexes = [
            models.Index(fields=['-created']),
        ]
    
    def __str__(self):
        return f'From {self.customer.email}: {self.subject}'
     