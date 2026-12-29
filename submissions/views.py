from django.shortcuts import render,get_object_or_404

from rest_framework.views import APIView
from rest_framework.generics import ListAPIView
from rest_framework.response import Response

from rest_framework_simplejwt.authentication import JWTAuthentication

from submissions.models import Applications
from submissions.serializers import ApplicationSerializer
from submissions.permissions import IsJobseekerUser

from works.models import Jobs

class ApplicationSubmissionView(APIView):

    authentication_classes = [JWTAuthentication]
    permission_classes = [IsJobseekerUser]

    def post(self,request,pk=None):

        job_id = pk

        job_object = get_object_or_404(Jobs,id=job_id)

        instance = Applications.objects.create(job=job_object,jobseeker=request.user)

        serializer_instance = ApplicationSerializer(instance)

        return Response(data=serializer_instance.data)

class ApplicationsListView(ListAPIView):

    authentication_classes = [JWTAuthentication]
    permission_classes = [IsJobseekerUser]

    def get(self,request):

        instance = Applications.objects.filter(jobseeker=request.user)

        serializer_instance = ApplicationSerializer(instance,many=True)

        return Response(data=serializer_instance.data)

class ApplicationRetrieveView(APIView):

    authentication_classes = [JWTAuthentication]
    permission_classes = [IsJobseekerUser]

    def get(self,request,pk=None):

        instance = get_object_or_404(Applications,id=pk)

        self.check_object_permissions(request,instance)

        serializer_instance = ApplicationSerializer(instance)

        return Response(data=serializer_instance.data)

    