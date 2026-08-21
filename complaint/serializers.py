
from rest_framework import serializers

from complaint.models import User,Complaint

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model=User
        fields=["username","password","email","phone"]

    def create(self,validated_data):
        return User.objects.create_user(**validated_data)

class ComplaintSerializer(serializers.ModelSerializer):
    class Meta:
        model=Complaint
        fields="__all__"
        read_only_fields=["id","user","reported_date"]

    

