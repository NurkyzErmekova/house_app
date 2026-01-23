from .models import Region,City,District,Property,Review
from modeltranslation.translator import TranslationOptions,register

@register(Region)
class RegionTranslationOptions(TranslationOptions):
    fields = ('name',)


@register(City)
class CityTranslationOptions(TranslationOptions):
    fields = ('name',)

@register(District)
class DistrictTranslationOptions(TranslationOptions):
    fields = ('name',)

@register(Property)
class PropertyTranslationOptions(TranslationOptions):
    fields = ('title','description','address')

@register(Review)
class ReviewTranslationOptions(TranslationOptions):
    fields = ('comment',)