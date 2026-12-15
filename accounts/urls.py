
from django.urls import path
from rest_framework.authtoken.views import ObtainAuthToken
from rest_framework_simplejwt.views import TokenObtainPairView,TokenRefreshView

from accounts.views import EmployerRegisterView,JobseekerRegisterView
from accounts.views import EmployerProfileUpdateView,EmployerProfileListView
from accounts.views import JobseekerProfileUpdateView,JobseekerProfileListView

urlpatterns = [

    # route for employer registration view
    path("employer/",EmployerRegisterView.as_view()),

    # route for jobseeker register view
    path("jobseeker/",JobseekerRegisterView.as_view()),

    # route for token authentication
    path("token/",ObtainAuthToken.as_view()),

    # route for employer profile update
    path("employer/profile/update/",EmployerProfileUpdateView.as_view()),

    # route for listing employer profile
    path("employer/profile/list/",EmployerProfileListView.as_view()),

    # route for jwt access token
    path("jwt/access/",TokenObtainPairView.as_view()),

    # route for jwt refresh token
    path("jwt/refresh/",TokenRefreshView.as_view()),

    # route for jobseeker profile update
    path("jobseeker/profile/update/",JobseekerProfileUpdateView.as_view()),

    # route for jobseeker profile list
    path("jobseeker/profile/list/",JobseekerProfileListView.as_view()),
]