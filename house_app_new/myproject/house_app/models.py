from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator, MaxValueValidator


class User(AbstractUser):
    ROLE_CHOICES = (
        ('admin', 'Администратор'),
        ('seller', 'Продавец'),
        ('buyer', 'Покупатель'),
    )
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=20, blank=True, null=True)
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='buyer')
    preferred_language = models.CharField(max_length=5, default='ru')


class Region(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class City(models.Model):
    region = models.ForeignKey(Region, on_delete=models.CASCADE, related_name='cities')
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class District(models.Model):
    city = models.ForeignKey(City, on_delete=models.CASCADE, related_name='districts')
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Property(models.Model):
    PROPERTY_TYPES = (
        ('apartment', 'Квартира'),
        ('house', 'Дом'),
        ('plot', 'Участок'),
        ('commercial', 'Коммерческая недвижимость'),
    )

    seller = models.ForeignKey(User, on_delete=models.CASCADE, related_name='properties')

    title = models.CharField(max_length=255)
    description = models.TextField()
    property_type = models.CharField(max_length=20, choices=PROPERTY_TYPES)
    region = models.ForeignKey(Region, on_delete=models.CASCADE , related_name='regions')
    city = models.ForeignKey(City, on_delete=models.CASCADE, related_name='cities')
    district = models.ForeignKey(District, on_delete=models.CASCADE, related_name='districts')
    address = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=12, decimal_places=2)
    area = models.FloatField()
    rooms = models.PositiveIntegerField(default=1)
    floor = models.IntegerField(null=True, blank=True)
    total_floors = models.IntegerField(null=True, blank=True)
    documents = models.FileField(upload_to='property_docs/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title



class PropertyImage(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='properties/')


class Review(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reviews_left')
    seller = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reviews_received')
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='reviews')
    rating = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)