
from django.urls import path

from submissions.views import ApplicationSubmissionView
from submissions.views import ApplicationsListView
from submissions.views import ApplicationRetrieveView
from submissions.views import ApplicationUpdateView

urlpatterns = [

    # route for submitting application
    path("jobs/<int:pk>/application/",ApplicationSubmissionView.as_view()),

    # route for listing applications
    path("application/",ApplicationsListView.as_view()),

    # route for retreiving applications
    path("application/<int:pk>/",ApplicationRetrieveView.as_view()),

    # route for updating application
    path("application/update/<int:pk>/",ApplicationUpdateView.as_view())
]