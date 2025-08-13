from rest_framework import serializers
from .models import Book,CustomUser,Review

class UserSerializer(serializers.ModelSerializer):
    password=serializers.CharField(write_only=True)

    class Meta:
        model=CustomUser
        fields=['id','username','first_name','last_name','email','type','password']
        
        def create(self,validated_data):
            password=validated_data.pop('password')
            user=CustomUser(**validated_data)
            user.set_password(password)
            user.save()
            return user


class ReviewSerializer(serializers.ModelSerializer):
    user=UserSerializer(read_only=True)
    class Meta:
        model=Review
        read_only_fields=['user']
        fields=['rating','comment','book','user']

class BookSerializer(serializers.ModelSerializer):
    author=UserSerializer(read_only=True)
    reviews=ReviewSerializer(many=True,read_only=True)
    class Meta:
        model=Book
        read_only_fields=['author']
        fields=['title','description','genre','author','reviews']
