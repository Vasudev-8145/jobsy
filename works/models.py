from django.db import models

from accounts.models import User

class Jobs(models.Model):

    employer = models.ForeignKey(User,on_delete=models.CASCADE)

    title = models.CharField(max_length=200)

    description = models.TextField()

    vaccancies = models.PositiveIntegerField()

    skills = models.CharField(max_length=200)

    qualification = models.CharField(max_length=200)

    salary = models.CharField(max_length=200)

    location = models.CharField(max_length=200)

    JOB_TYPE_CHOICES = (
        ("full time","full time"),
        ("part time","part time"),
        ("internship","internship"),
        ("contract","contract")
    )

    job_type = models.CharField(max_length=200,choices=JOB_TYPE_CHOICES,default="full time")

    experience = models.CharField(max_length=200)

    last_date = models.DateField()

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
    