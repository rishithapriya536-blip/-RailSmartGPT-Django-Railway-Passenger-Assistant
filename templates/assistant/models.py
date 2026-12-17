from django.conf import settings
from django.db import models

class Train(models.Model):
    number = models.CharField(max_length=10, unique=True)
    name = models.CharField(max_length=150)
    source = models.CharField(max_length=120, db_index=True)
    destination = models.CharField(max_length=120, db_index=True)
    departure = models.CharField(max_length=20)
    arrival = models.CharField(max_length=30)
    running_days = models.CharField(max_length=80, default='Daily')
    classes = models.CharField(max_length=100, default='SL, 3A, 2A')
    duration = models.CharField(max_length=40, blank=True)
    fare_from = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    is_demo = models.BooleanField(default=True)

    def __str__(self):
        return f'{self.number} - {self.name}'

class ChatMessage(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    question = models.TextField()
    answer = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering = ['-created_at']

class BookingRequest(models.Model):
    STATUS = [('received','Received'),('reviewing','Reviewing'),('contacted','Contacted'),('closed','Closed')]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    passenger_name = models.CharField(max_length=120)
    source = models.CharField(max_length=120)
    destination = models.CharField(max_length=120)
    journey_date = models.DateField()
    passengers = models.PositiveSmallIntegerField(default=1)
    train_preference = models.CharField(max_length=120, blank=True)
    contact_number = models.CharField(max_length=20, blank=True)
    notes = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS, default='received')
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering = ['-created_at']

class PassengerEnquiry(models.Model):
    STATUS = [('open','Open'),('in_progress','In progress'),('resolved','Resolved')]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    subject = models.CharField(max_length=160)
    message = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS, default='open')
    admin_response = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    resolved = models.BooleanField(default=False)
    class Meta:
        ordering = ['-created_at']
