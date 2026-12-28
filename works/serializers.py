
from rest_framework import serializers
from datetime import datetime

from works.models import Jobs

class JobSerializer(serializers.ModelSerializer):

    employer = serializers.StringRelatedField(read_only=True)

    class Meta:

        model = Jobs

        fields = "__all__"

        read_only_fields = ["id","employer","created_at","updated_at"]

    def validate(self,validated_data):

        last_date = validated_data.get("last_date")

        if last_date<datetime.today().date():

            raise serializers.ValidationError("Please enter a valid date")

        return validated_data
    