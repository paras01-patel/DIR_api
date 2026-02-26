from rest_framework import serializers
from .models import Data



    
    
class DataSerializer(serializers.Serializer):
    name=serializers.CharField()
    email = serializers.EmailField()
    contact = serializers.CharField(max_length=200)
    age = serializers.IntegerField()
    def create(self, validated_data):
        return Data.objects.create(**validated_data)

    def update(self, instance, validated_data):
        
        instance.name = validated_data.get('name', instance.name)
        instance.email = validated_data.get('email', instance.email)
        instance.contact = validated_data.get('contact', instance.contact)
        instance.age = validated_data.get('age', instance.age)
        instance.save()
        return instance

    