
from rest_framework import serializers

from accounts.models import User
from accounts.models import EmployerProfile,JobseekerProfile

class EmployerSerializer(serializers.ModelSerializer):

    class Meta:

        model = User

        fields = ["id","username","email","password","phone","role"]

        read_only_fields = ["id","role"]

    def create(self, validated_data):
        return User.objects.create_superuser(**validated_data,role="employer")

class JobseekerSerializer(serializers.ModelSerializer):

    class Meta:

        model = User

        fields = ["id","username","email","password","role","phone"]

        read_only_fields = ["id","role"]

    def create(self, validated_data):
        return User.objects.create_user(**validated_data,role="jobseeker")

class EmployerProfileSerializer(serializers.ModelSerializer):

    employer = serializers.StringRelatedField()

    class Meta:

        model = EmployerProfile

        fields = "__all__"

        read_only_fields = ["id","employer","created_at","updated_at"]

class JobseekerProfileSerializer(serializers.ModelSerializer):

    jobseeker = serializers.StringRelatedField()

    class Meta:

        model = JobseekerProfile

        fields = "__all__"

        read_only_fields = ["id","jobseeker","created_at","updated_at"]
        