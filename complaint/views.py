from django.shortcuts import render

from rest_framework.generics import CreateAPIView,ListAPIView,RetrieveUpdateDestroyAPIView
from complaint.serializers import UserSerializer,ComplaintSerializer
from rest_framework import permissions,authentication
from complaint.models import User,Complaint
from complaint.permissions import OwnerOnly
# Create your views here.
class UserView(CreateAPIView):
    serializer_class=UserSerializer

class ComplaintCreateList(CreateAPIView,ListAPIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated]
    serializer_class=ComplaintSerializer

    def perform_create(self, serializer):
        return serializer.save(user=self.request.user)
    
    def get_queryset(self):
        return Complaint.objects.filter(user=self.request.user)
    
class ComplaintRetrievUpdateDelete(RetrieveUpdateDestroyAPIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[OwnerOnly]
    serializer_class=ComplaintSerializer

    queryset=Complaint.objects.all()

