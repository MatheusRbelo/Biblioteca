from rest_framework import serializers
from .models import Leitor


class LeitorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Leitor
        fields = '__all__'
        extra_kwargs = {'senha': {'write_only': True}}
