from rest_framework import serializers
from django.conf import settings
from .models import Application

class ApplicationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Application
        fields = ['name', 'phone', 'sport_type']
    
    def validate(self, data):
        # Проверка, что все поля заполнены
        if not data.get('name'):
            raise serializers.ValidationError("Поле 'name' обязательно")
        
        if not data.get('phone'):
            raise serializers.ValidationError("Поле 'phone' обязательно")
        
        if not data.get('sport_type'):
            raise serializers.ValidationError("Поле 'sport_type' обязательно")
        
        # Проверка, что вид спорта есть в списке
        if data['sport_type'] not in settings.SPORT_TYPES:
            raise serializers.ValidationError(
                f"Выберите вид спорта из списка: {', '.join(settings.SPORT_TYPES)}"
            )
        
        # Простая проверка телефона (начинается с +7 или 8)
        phone = data['phone']
        if not (phone.startswith('+7') or phone.startswith('8')):
            raise serializers.ValidationError("Телефон должен начинаться с +7 или 8")
        
        # Проверка длины телефона (примерно)
        if len(phone) < 10 or len(phone) > 15:
            raise serializers.ValidationError("Неверная длина номера телефона")
        
        return data