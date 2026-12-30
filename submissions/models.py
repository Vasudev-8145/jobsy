from django.db import models

from works.models import Jobs
from accounts.models import User

class Applications(models.Model):

    job = models.ForeignKey(Jobs,on_delete=models.CASCADE,related_name="applications")

    jobseeker = models.ForeignKey(User,on_delete=models.CASCADE,related_name="applications")

    resume = models.FileField(null=True)

    STATUS_CHOICES = (
        ("pending","pending"),
        ("shortlisted","shortlisted"),
        ("rejected","rejected")
    )

    status = models.CharField(max_length=200,choices=STATUS_CHOICES,default="pending")

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:

        unique_together = ("job","jobseeker")

    # class Meta:

    #     constraints = [

    #         models.UniqueConstraint(

    #             fields=["job", "jobseeker"],

    #             name="unique_job_application"

    #         )

    #     ]

    def __str__(self):
        return f"{self.jobseeker.username} - {self.job.title} ({self.status})"
    