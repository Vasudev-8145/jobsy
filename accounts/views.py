from django.shortcuts import render

from rest_framework.views import APIView
from rest_framework.response import Response

from accounts.models import User
from accounts.serializers import EmployerSerializer,JobseekerSerializer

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
        