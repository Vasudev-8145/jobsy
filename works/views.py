from django.shortcuts import render,get_object_or_404

from rest_framework.views import APIView
from rest_framework.generics import ListAPIView,CreateAPIView,RetrieveAPIView
from rest_framework.response import Response
from rest_framework import authentication,permissions

from rest_framework_simplejwt.authentication import JWTAuthentication

from works.models import Jobs
from works.serializers import JobSerializer
from works.permissions import IsEmployerUser

class JobsListView(ListAPIView):

    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [IsEmployerUser]

    serializer_class = JobSerializer

    def get_queryset(self):

        return Jobs.objects.filter(employer=self.request.user)

class JobsCreateView(CreateAPIView):

    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [permissions.IsAdminUser]

    serializer_class = JobSerializer

    def perform_create(self, serializer):

        return serializer.save(employer=self.request.user)

class JobsRetrieveView(RetrieveAPIView):

    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [IsEmployerUser]

    serializer_class = JobSerializer
    queryset = Jobs.objects.all()

class JobsUpdateDeleteView(APIView):

    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [IsEmployerUser]

    def put(self,request,pk=None):

        form_data = request.data

        instance = get_object_or_404(Jobs,id=pk)

        self.check_object_permissions(request,instance)

        serializer_instance = JobSerializer(data=form_data,instance=instance)

        if serializer_instance.is_valid():

            serializer_instance.save()

            return Response(data=serializer_instance.data)

        else:

            return Response(data=serializer_instance.errors)

    def delete(self,request,pk=None):

        instance = get_object_or_404(Jobs,id=pk)

        self.check_object_permissions(request,instance)

        instance.delete()

        return Response({"message":"deleted"})

class JobsFilterView(ListAPIView):

    authentication_classes = [JWTAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    serializer_class = JobSerializer

    def get_queryset(self):

        qs = Jobs.objects.all()

        query_parameters = self.request.query_params

        if "title" in query_parameters:

            title = query_parameters.get("title")

            qs = qs.filter(title__iexact=title)

        if "skills" in query_parameters:

            skills = query_parameters.get("skills")

            qs = qs.filter(skills__iexact=skills)

        if "location" in query_parameters:

            location = query_parameters.get("location")

            qs = qs.filter(location__iexact=location)

        if "job_type" in query_parameters:

            job_type = query_parameters.get("job_type")

            qs = qs.filter(job_type__iexact=job_type)

        return qs

    