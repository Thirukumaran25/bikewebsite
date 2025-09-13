from rest_framework import serializers
from .models import Bike, ContactInquiry

class BikeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Bike
        fields = '__all__'

