from .models import (User,Region,City,District,Property,PropertyImage,Review)
from rest_framework import serializers

class UserListSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['last_name','first_name','role']

class UserDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = '__all__'

class UserReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email']

class RegionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Region
        fields = ['name']


class CityListSerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ['id', 'name']

class CityLNameSerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ['name']

class CityDetailSerializer(serializers.ModelSerializer):
    cities = CityListSerializer(many=True, read_only=True)
    class Meta:
        model = City
        fields = ['name','region']

class DistrictSerializer(serializers.ModelSerializer):
    class Meta:
        model = District
        fields = '__all__'

class PropertyImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = PropertyImage
        fields = ['image']

class PropertyListSerializer(serializers.ModelSerializer):
    city = CityLNameSerializer()
    images = PropertyImageSerializer(many=True, read_only=True)
    class Meta:
        model = Property
        fields = ['id','title','images','property_type','city','region','district','description']
class ReviewSerializer(serializers.ModelSerializer):
    author = UserReviewSerializer()
    created_at = serializers.DateTimeField(format='%d-%m-%Y %H:%M')
    class Meta:
        model = Review
        fields = ['id','author','seller','rating','comment','created_at']

class PropertyDetailSerializer(serializers.ModelSerializer):
    images = PropertyImageSerializer(many=True, read_only=True)
    reviews = ReviewSerializer(many=True, read_only=True)
    city = CityLNameSerializer()
    class Meta:
        model = Property
        fields = ['id','title','property_type','images','seller','description','city','reviews',
                  'address','price','area','rooms','documents','created_at']









