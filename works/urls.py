
from django.urls import path

from works.views import JobsListView
from works.views import JobsCreateView
from works.views import JobsRetrieveView
from works.views import JobsUpdateDeleteView
from works.views import JobsFilterView

urlpatterns = [

    # route for listing jobs
    path("jobs/all/",JobsListView.as_view()),

    # route for adding jobs
    path("jobs/add/",JobsCreateView.as_view()),

    # route for retreiving one job
    path("jobs/<int:pk>/one/",JobsRetrieveView.as_view()),

    # route for updating job
    path("jobs/<int:pk>/",JobsUpdateDeleteView.as_view()),

    # route for filtering jobs
    path("jobs/filter/",JobsFilterView.as_view()),
]