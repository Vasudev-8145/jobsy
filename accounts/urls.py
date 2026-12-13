
from django.urls import path

from accounts.views import EmployerRegisterView,JobseekerRegisterView

urlpatterns = [

    # route for employer registration view
    path("employer/",EmployerRegisterView.as_view()),

    # route for jobseeker register view
    path("jobseeker/",JobseekerRegisterView.as_view()),
]