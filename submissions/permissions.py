
from rest_framework.permissions import BasePermission

class IsJobseekerUser(BasePermission):

    def has_object_permission(self, request, view, obj):
        return request.user == obj.jobseeker

class IsEmployer(BasePermission):

    def has_object_permission(self, request, view, obj):
        return request.user == obj.job.employer