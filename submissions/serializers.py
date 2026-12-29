
from rest_framework import serializers

from submissions.models import Applications

class ApplicationSerializer(serializers.ModelSerializer):

    job = serializers.StringRelatedField(read_only=True)
    jobseeker = serializers.StringRelatedField(read_only=True)

    class Meta:

        model = Applications

        fields = "__all__"

        read_only_fields = ["id","job","jobseeker","status","created_at","updated_at"]
        

