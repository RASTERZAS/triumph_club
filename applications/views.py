from django.conf import settings
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Application
from .serializers import ApplicationSerializer

@api_view(['GET'])
def get_sports(request):
    """Возвращает список доступных видов спорта"""
    return JsonResponse(settings.SPORT_TYPES, safe=False)

@csrf_exempt  # ОТКЛЮЧАЕМ CSRF ПОЛНОСТЬЮ
@api_view(['POST'])
def create_application(request):
    """Создает новую заявку (CSRF отключен)"""
    try:
        # Простой разбор JSON
        import json
        data = json.loads(request.body)
        
        # Создаем заявку вручную, без сериализатора
        app = Application.objects.create(
            name=data.get('name'),
            phone=data.get('phone'),
            sport_type=data.get('sport_type')
        )
        
        return JsonResponse({
            "message": "Заявка успешно создана!",
            "data": {
                "name": app.name,
                "phone": app.phone,
                "sport_type": app.sport_type
            }
        }, status=201)
        
    except Exception as e:
        return JsonResponse({
            "errors": str(e)
        }, status=400)

def application_form(request):
    """Отображает HTML-форму"""
    return render(request, 'applications/application_form.html')


import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Application

@csrf_exempt
def simple_create_application(request):
    """Простой view без DRF и без CSRF"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            app = Application.objects.create(
                name=data.get('name'),
                phone=data.get('phone'),
                sport_type=data.get('sport_type')
            )
            return JsonResponse({
                "message": "Заявка успешно создана!",
                "data": {
                    "name": app.name,
                    "phone": app.phone,
                    "sport_type": app.sport_type
                }
            }, status=201)
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=400)
    return JsonResponse({"error": "Метод не поддерживается"}, status=405)