from django.shortcuts import render

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import authentication,permissions
from rest_framework_simplejwt.authentication import JWTAuthentication

from accounts.models import EmployerProfile,JobseekerProfile
from accounts.serializers import EmployerSerializer,JobseekerSerializer
from accounts.serializers import EmployerProfileSerializer,JobseekerProfileSerializer
from accounts.permissions import IsEmployer,IsJobseeker

class EmployerRegisterView(APIView):

    def post(self,request):

        form_data = request.data

        serializer_instance = EmployerSerializer(data=form_data)

        if serializer_instance.is_valid():

            serializer_instance.save()

            return Response(data=serializer_instance.data)

        else:

            return Response(data=serializer_instance.errors)

class JobseekerRegisterView(APIView):

    def post(self,request):

        form_data = request.data

        serializer_instance = JobseekerSerializer(data=form_data)

        if serializer_instance.is_valid():

            serializer_instance.save()

            return Response(data=serializer_instance.data)

        else:

            return Response(data=serializer_instance.errors)

class EmployerProfileUpdateView(APIView):

    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [IsEmployer]

    def put(self,request):

        form_data = request.data

        employer_profile_object = EmployerProfile.objects.get(employer=request.user)

        serializer_instance = EmployerProfileSerializer(data=form_data,instance=employer_profile_object)

        if serializer_instance.is_valid():

            serializer_instance.save()

            return Response(data=serializer_instance.data)

        else:

            return Response(data=serializer_instance.errors)

class EmployerProfileListView(APIView):

    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [IsEmployer]

    def get(self,request):

        instance = request.user.employer

        serializer_instance = EmployerProfileSerializer(instance)

        return Response(data=serializer_instance.data)

class JobseekerProfileUpdateView(APIView):

    authentication_classes = [JWTAuthentication]
    permission_classes = [IsJobseeker]

    def put(self,request):

        form_data = request.data

        jobseeker_profile_instance = JobseekerProfile.objects.get(jobseeker=request.user)

        serializer_instance = JobseekerProfileSerializer(data=form_data,instance=jobseeker_profile_instance)

        if serializer_instance.is_valid():

            serializer_instance.save()

            return Response(data=serializer_instance.data)

        else:

            return Response(data=serializer_instance.errors)

class JobseekerProfileListView(APIView):

    authentication_classes = [JWTAuthentication]
    permission_classes = [IsJobseeker]

    def get(self,request):

        instance = request.user.jobseeker

        serializer_instance = JobseekerProfileSerializer(instance)

        return Response(data=serializer_instance.data)
    