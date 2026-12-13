from django.db import models

from django.contrib.auth.models import AbstractUser
from django.db.models.signals import post_save
from django.core.mail import send_mail

class User(AbstractUser):

    phone = models.CharField(max_length=12,unique=True)

    ROLE_CHOICES = (
        ("employer","employer"),
        ("jobseeker","jobseeker")
    )

    role = models.CharField(max_length=50,choices=ROLE_CHOICES,default="jobseeker")

class EmployerProfile(models.Model):

    employer = models.OneToOneField(User,on_delete=models.CASCADE,related_name="employer")

    company_name = models.CharField(max_length=200,null=True)

    founded_year = models.CharField(max_length=200,null=True)

    company_size = models.CharField(max_length=200,null=True)

    COMPANY_TYPE_CHOICES = (
        ("startup","startup"),
        ("mnc","mnc"),
        ("government","government"),
        ("agency","agency")
    )

    company_type = models.CharField(max_length=200,choices=COMPANY_TYPE_CHOICES,null=True)

    location = models.CharField(max_length=200,null=True)

    profile_picture = models.ImageField(upload_to="cover_pics",null=True)

    website_link = models.URLField(null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.company_name

class JobseekerProfile(models.Model):

    jobseeker = models.OneToOneField(User,on_delete=models.CASCADE,related_name="jobseeker")

    title = models.CharField(max_length=200,null=True)

    experience = models.CharField(max_length=200,null=True)

    skills = models.CharField(max_length=200,null=True)

    qualification = models.CharField(max_length=200,null=True)

    location = models.CharField(max_length=200,null=True)

    profile_picture = models.ImageField(upload_to="cover_pics",null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

def create_employer_profile(sender,instance,created,*args,**kwargs):

    if created and instance.role == "employer":

        EmployerProfile.objects.create(employer=instance)

post_save.connect(create_employer_profile,User)

def create_jobseeker_profile(sender,instance,created,*args,**kwargs):

    if created and instance.role == "jobseeker":

        JobseekerProfile.objects.create(jobseeker=instance)

post_save.connect(create_jobseeker_profile,User)

def send_invitation_mail(sender,instance,created,*args,**kwargs):

    if created and instance.role == "employer" or instance.role == "jobseeker":

        send_mail(
            "Account creation confirmation",
            "you have successfully created your account in jobsy",
            "vasudevcptb@gmail.com",
            ["hussinmuhasina@gmail.com"],
        )

post_save.connect(send_invitation_mail,sender=User)
