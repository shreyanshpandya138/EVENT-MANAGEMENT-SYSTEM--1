from django.db import models
from django.contrib.auth.models import User

class UserProfile(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE)
    full_name=models.CharField(max_length=100)
    bio=models.TextField(blank=True)
    location=models.CharField(max_length=100, blank=True)
    profile_picture=models.ImageField(upload_to="profiles/",blank=True,null=True)
    def __str__(self): return self.full_name

class Event(models.Model):
    organizer=models.ForeignKey(User,on_delete=models.CASCADE)
    title=models.CharField(max_length=200)
    description=models.TextField()
    location=models.CharField(max_length=200)
    start_time=models.DateTimeField()
    end_time=models.DateTimeField()
    is_public=models.BooleanField(default=True)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    invited_users=models.ManyToManyField(User, related_name="invited", blank=True)

class RSVP(models.Model):
    STATUS_CHOICES=[('Going','Going'),('Maybe','Maybe'),('Not Going','Not Going')]
    event=models.ForeignKey(Event,on_delete=models.CASCADE)
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    status=models.CharField(max_length=20,choices=STATUS_CHOICES)

class Review(models.Model):
    event=models.ForeignKey(Event,on_delete=models.CASCADE)
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    rating=models.IntegerField()
    comment=models.TextField()
    created_at=models.DateTimeField(auto_now_add=True)
